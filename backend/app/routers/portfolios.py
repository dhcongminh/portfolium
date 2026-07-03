from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import ContactMessage, Portfolio, User, Visit
from ..schemas import (
    AnalyticsOut,
    ContactMessageOut,
    PortfolioCreate,
    PortfolioOut,
    PortfolioUpdate,
    default_portfolio_data,
    DEFAULT_SECTION_ORDER,
)
from ..security import get_current_user
from ..services import ai, cv_parser

router = APIRouter(prefix="/portfolios", tags=["portfolios"])

MAX_UPLOAD_BYTES = 8 * 1024 * 1024


def _owned_portfolio(portfolio_id: int, user: User, db: Session) -> Portfolio:
    portfolio = db.get(Portfolio, portfolio_id)
    if portfolio is None or portfolio.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Portfolio not found")
    return portfolio


@router.get("", response_model=list[PortfolioOut])
def list_portfolios(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(
        select(Portfolio).where(Portfolio.user_id == user.id).order_by(Portfolio.updated_at.desc())
    ).all()


@router.post("", response_model=PortfolioOut, status_code=status.HTTP_201_CREATED)
def create_portfolio(
    payload: PortfolioCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if db.scalar(select(Portfolio).where(Portfolio.slug == payload.slug)):
        raise HTTPException(status.HTTP_409_CONFLICT, "This URL slug is already taken")
    data = default_portfolio_data()
    data["hero"]["name"] = user.full_name
    portfolio = Portfolio(
        user_id=user.id,
        slug=payload.slug,
        title=payload.title,
        data=data,
        section_order=list(DEFAULT_SECTION_ORDER),
    )
    db.add(portfolio)
    db.commit()
    db.refresh(portfolio)
    return portfolio


@router.get("/{portfolio_id}", response_model=PortfolioOut)
def get_portfolio(
    portfolio_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    return _owned_portfolio(portfolio_id, user, db)


@router.patch("/{portfolio_id}", response_model=PortfolioOut)
def update_portfolio(
    portfolio_id: int,
    payload: PortfolioUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    updates = payload.model_dump(exclude_unset=True)
    if "slug" in updates and updates["slug"] != portfolio.slug:
        if db.scalar(select(Portfolio).where(Portfolio.slug == updates["slug"])):
            raise HTTPException(status.HTTP_409_CONFLICT, "This URL slug is already taken")
    for field, value in updates.items():
        setattr(portfolio, field, value)
    db.commit()
    db.refresh(portfolio)
    return portfolio


@router.delete("/{portfolio_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_portfolio(
    portfolio_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    db.delete(portfolio)
    db.commit()


@router.post("/{portfolio_id}/import-cv", response_model=PortfolioOut)
async def import_cv(
    portfolio_id: int,
    file: UploadFile,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    content = await file.read()
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, "File too large (max 8MB)")
    try:
        text = cv_parser.extract_text(file.filename or "", content)
    except ValueError as exc:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(exc))
    if not text.strip():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Could not extract any text from the file")

    parsed = cv_parser.parse_cv(text)
    merged = {**default_portfolio_data(), **portfolio.data}
    for key, value in parsed.items():
        if value:
            merged[key] = value
    portfolio.data = merged
    db.commit()
    db.refresh(portfolio)
    return portfolio


@router.post("/{portfolio_id}/generate-bio")
def generate_bio(
    portfolio_id: int,
    style: str = "professional",
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    bio = ai.generate_bio(portfolio.data, style)
    if bio is None:
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "AI service is not configured. Set AI_BASE_URL on the server.",
        )
    return {"bio": bio.strip()}


@router.get("/{portfolio_id}/analytics", response_model=AnalyticsOut)
def analytics(
    portfolio_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    total = db.scalar(select(func.count(Visit.id)).where(Visit.portfolio_id == portfolio.id)) or 0

    since = datetime.utcnow() - timedelta(days=30)
    day = func.date_trunc("day", Visit.created_at)
    rows = db.execute(
        select(day.label("day"), func.count(Visit.id))
        .where(Visit.portfolio_id == portfolio.id, Visit.created_at >= since)
        .group_by(day)
        .order_by(day)
    ).all()
    views_by_day = [{"day": r[0].date().isoformat(), "count": r[1]} for r in rows]

    ref_rows = db.execute(
        select(Visit.referrer, func.count(Visit.id))
        .where(Visit.portfolio_id == portfolio.id, Visit.referrer != "")
        .group_by(Visit.referrer)
        .order_by(func.count(Visit.id).desc())
        .limit(10)
    ).all()
    top_referrers = [{"referrer": r[0], "count": r[1]} for r in ref_rows]

    return AnalyticsOut(total_views=total, views_by_day=views_by_day, top_referrers=top_referrers)


@router.get("/{portfolio_id}/messages", response_model=list[ContactMessageOut])
def messages(
    portfolio_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    portfolio = _owned_portfolio(portfolio_id, user, db)
    return db.scalars(
        select(ContactMessage)
        .where(ContactMessage.portfolio_id == portfolio.id)
        .order_by(ContactMessage.created_at.desc())
        .limit(200)
    ).all()
