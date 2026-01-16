from app.repositories.base_repository import BaseRepository
from app.models.shop import Shop
from sqlalchemy import and_, or_
from sqlalchemy.orm import joinedload

class ShopRepository(BaseRepository):
    model = Shop

    def get_shop(self, content=None):
        query = self.session.query(Shop)

        query = query.options(
            joinedload(Shop.pictures)
        )
        if content != '':
            query = query.filter(
                or_(
                    Shop.name.ilike(f'%{content}%'),
                    Shop.address.ilike(f'%{content}%')
                )
            )
        query = query.all()
        return query


