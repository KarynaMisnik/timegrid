import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


class TimeGridApplication(Gtk.Application):

    def __init__(self):
        super().__init__(application_id="io.github.karynamisnik.timegrid")

    def do_activate(self):
        window = self.get_active_window()

        if window is None:
            window = Gtk.ApplicationWindow(application=self)
            window.set_title("TimeGrid")
            window.set_default_size(1200, 800)

        window.present()
