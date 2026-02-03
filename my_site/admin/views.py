from sqladmin import ModelView
from my_site.database.models import UserProfile, Category, SubCategory, Product, ProductImage, Review


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.category_name]


class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.subcategory_name]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.product_name]

class ReviewAdmin(ModelView, model=SubCategory):
    column_list = [Review.rating]


class ProductImageAdmin(ModelView, model=Product):
    column_list = [ProductImage.product]
