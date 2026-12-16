from products.models import Product
# SE-ABCD-DDMMYY-XXXX
# SE-STRY-141226-0001


def generate_sku(p: Product) -> str:
    category = p.category.name
    cat = category[:2] + category[-2:] 
    date_str = p.created_at.strftime("%d%m%y")
    return f"SE-{cat.upper()}-{date_str}-{str(p.pk).zfill(4)}"
