import os
from model import TrackerModel
from view import TrackerView
from controller import TrackerController
import database_setup

def main():
    if not os.path.exists('tracker.db'):
        database_setup.setup_database()

    model = TrackerModel()
    view = TrackerView()
    controller = TrackerController(model, view)
    view.set_controller(controller)
    
    controller.index()
    view.mainloop()

if __name__ == "__main__":
    main()