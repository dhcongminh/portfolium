from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import SessionLocal, get_db
from ..models import ContactMessage, Portfolio, Visit
from ..schemas import ContactIn, PublicPortfolioOut

router = APIRouter(prefix="/public", tags=["public"])


def _record_visit(portfolio_id: int, referrer: str, user_agent: str) -> None:
    db = SessionLocal()
    try:
        db.add(
            Visit(
                portfolio_id=portfolio_id,
                referrer=referrer[:500],
                user_agent=user_agent[:500],
            )
        )
        db.commit()
    finally:
        db.close()


@router.get("/{slug}", response_model=PublicPortfolioOut)
def public_portfolio(
    slug: str,
    request: Request,
    background: BackgroundTasks,
    db: Session = Depends(get_db),
):
    portfolio = db.scalar(
        select(Portfolio).where(Portfolio.slug == slug, Portfolio.is_published.is_(True))
    )
    if portfolio is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Portfolio not found")
    background.add_task(
        _record_visit,
        portfolio.id,
        request.headers.get("referer", ""),
        request.headers.get("user-agent", ""),
    )
    return portfolio


@router.post("/{slug}/contact", status_code=status.HTTP_201_CREATED)
def contact(slug: str, payload: ContactIn, db: Session = Depends(get_db)):
    if payload.website:  # honeypot field filled in — silently drop bot submissions
        return {"ok": True}
    portfolio = db.scalar(
        select(Portfolio).where(Portfolio.slug == slug, Portfolio.is_published.is_(True))
    )
    if portfolio is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Portfolio not found")
    if not portfolio.data.get("contact_enabled", True):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Contact form is disabled")
    db.add(
        ContactMessage(
            portfolio_id=portfolio.id,
            sender_name=payload.sender_name,
            sender_email=payload.sender_email,
            message=payload.message,
        )
    )
    db.commit()
    return {"ok": True}
