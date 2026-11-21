from sqlmodel import SQLModel ,Field 
class Product(SQLModel,table=True):
    id :int = Field(default = None , primary_key=True )
    name :str = Field(max_length=999)
    price : float =Field(gt=0)
    __tablename__ = "products"

