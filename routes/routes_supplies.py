from flask import Blueprint
from models.db import db
from models.supplies import Supply

routes_supplies = Blueprint ('routes_supplies', __name__, url_prefix='/supplies')

@routes_supplies.route('/') 
def get_supplies():
    return "lista de insumos"

@routes_supplies.route('/create', methods=['POST'])
def create_supply():
    return "crear insumo"

@routes_supplies.route('/delete/<int:supply_id>', methods=['POST'])
def delete_supply(supply_id):
    return f"eliminar insumo"

@routes_supplies.route('/update/<int:supply_id>', methods=['POST'])
def update_supply(supply_id):
    return f"actualizar insumo"