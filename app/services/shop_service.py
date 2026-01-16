from app.repositories.shop_repository import ShopRepository

class ShopService:
    def __init__(self):
        self.repo = ShopRepository()

    def search_shop(self, content):
        shop = self.repo.get_shop(content)
        return shop
