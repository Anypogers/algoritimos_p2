import json
from os import error

DATA_FILE = "data.json"

def _save_data(data):
  if data == None:
    data = {"pedidos":[], "estoque": [], "filamento": []}
  with open(DATA_FILE, "w") as file:
    json.dump(data, file, indent=2)

def _load_data():
  try:
    with open(DATA_FILE, "r") as file:
      return json.load(file)
  except FileNotFoundError:
    return {}

_data = _load_data()

def get_data(dataType):
  if _data[dataType]:
    return _data[dataType]
  return None

def add_new_data(dataType, element):
  nome = element["nome"].strip()
  element["nome"] = " ".join([palavra[:1].upper() + palavra[1:].lower() for palavra in nome.split()])
  _data[dataType].append(element)
  _save_data(_data)

def change_data_quantity(dataType, element, quantity):
  newElement = {"nome": element["nome"], "quantidade": element["quantidade"] + quantity}
  if newElement["quantidade"] > 0:
    _data[dataType] = [newElement if e == element else e for e in _data[dataType]]
  else:
    _data[dataType].remove(element)
  _save_data(_data)