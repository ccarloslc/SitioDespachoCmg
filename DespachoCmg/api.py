from ninja import NinjaAPI

from agenda.api import router as agenda_router

api = NinjaAPI()

api.add_router("/agenda/", agenda_router)
