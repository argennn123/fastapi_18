import uvicorn
from fastapi import FastAPI
from my_site.admin.setup import setup_admin
from my_site.api import user, category, auth, sub_category, product, product_image, review



store_app = FastAPI(title='Store Site')
setup_admin(store_app)
store_app.include_router(user.user_router)
store_app.include_router(category.category_router)
store_app.include_router(auth.auth_router)
store_app.include_router(sub_category.sub_category_router)
store_app.include_router(product.product_router)
store_app.include_router(product_image.product_image_router)
store_app.include_router(review.review_router)


if __name__ == "__main__":
    uvicorn.run(store_app, host='127.0.0.1', port=8001)

