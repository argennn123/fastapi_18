from sqladmin import Admin
from fastapi import FastAPI
from .views import ProductAdmin, SubCategoryAdmin, CategoryAdmin, UserProfileAdmin, ProductImageAdmin, ReviewAdmin
from my_site.database.db import engine


def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(SubCategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(ProductImageAdmin)

