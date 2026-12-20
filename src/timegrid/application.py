import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk
from timegrid.ui.main_window import MainWindow


class TimeGridApplication(Gtk.Application):

    def __init__(self):
        super().__init__(application_id="io.github.karynamisnik.timegrid")

    def do_activate(self):
        window = self.get_active_window()

        if window is None:
            window = MainWindow(self)

        window.present()