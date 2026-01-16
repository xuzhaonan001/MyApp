from flask import Blueprint, request, jsonify
from app.services.shop_service import ShopService
from flask import current_app

shop_bp = Blueprint('shop', __name__)
service = ShopService()

@shop_bp.route('search', methods=['GET'])
def search():
    keyword = request.args.get('keyword', '').strip()

    results = service.search_shop(keyword)

    file_base_url = current_app.config['FILES_URL']
    
    data = [
        {
            "id": shop.id,
            "name": shop.name,
            "address": shop.address,
            "pictures": [
                {"id": pic.id, "url": f"{file_base_url}{pic.url}" , "description": pic.description}
                for pic in (shop.pictures or [])
            ]
        }
        for shop in results
    ]

    return jsonify(data)