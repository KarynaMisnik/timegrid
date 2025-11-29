from gi.repository import Gtk


class MainWindow(Gtk.ApplicationWindow):

    def __init__(self, application):
        super().__init__(application=application)

        self.set_title("TimeGrid")
        self.set_default_size(1200, 800)
