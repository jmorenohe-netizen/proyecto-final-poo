import json
import os


class Product:
    def __init__(self, product_id, name, price, description=None):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.description = description

    def to_dict(self):
        """Convierte el producto a diccionario"""
        return {
            'product_id': self.product_id,
            'name': self.name,
            'price': self.price,
            'description': self.description
        }

    @staticmethod
    def from_dict(data):
        """Crea un producto desde un diccionario"""
        return Product(
            product_id=data.get('product_id'),
            name=data.get('name'),
            price=data.get('price'),
            description=data.get('description')
        )

    def save(self):
        """Guarda el producto en un archivo JSON"""
        data_dir = os.path.join('src', 'app', 'data', 'product')
        os.makedirs(data_dir, exist_ok=True)

        file_path = os.path.join(data_dir, f'{self.product_id}_product.json')
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=4, ensure_ascii=False)

    @staticmethod
    def load(product_id):
        """Carga un producto desde un archivo JSON"""
        file_path = os.path.join(
            'src', 'app', 'data', 'product', f'{product_id}_product.json'
        )
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return Product.from_dict(data)
        return None

    @staticmethod
    def get_all():
        """Obtiene todos los productos guardados"""
        data_dir = os.path.join('src', 'app', 'data', 'product')
        products = []

        if os.path.exists(data_dir):
            for filename in os.listdir(data_dir):
                if filename.endswith('_product.json'):
                    product_id = filename.replace('_product.json', '')
                    product = Product.load(product_id)
                    if product:
                        products.append(product)
        return products

    def delete(self):
        """Elimina el archivo del producto"""
        file_path = os.path.join(
            'src', 'app', 'data', 'product', f'{self.product_id}_product.json'
        )
        if os.path.exists(file_path):
            os.remove(file_path)

    def __repr__(self):
        return (
            f"Product(id={self.product_id}, name={self.name}, "
            f"price={self.price})"
        )
