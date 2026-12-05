"""Fedora GTK viewer for the current tactile command. Datagrams stay on this machine."""
import json
import math
import socket
import sys

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import GLib, Gtk

sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
sock.bind(sys.argv[1])
sock.setblocking(False)
window = Gtk.Window(title="Fly Navigator • Tactile handle")
window.set_default_size(410, 420)
box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
window.add(box)
area = Gtk.DrawingArea()
box.pack_start(area, True, True, 0)
status = Gtk.Label(label="Waiting for Webots")
box.pack_start(status, False, False, 4)
box.pack_start(Gtk.Label(label="Amber • bump     Red • halt     Purple • step here     Teal • open     Gray • unknown"), False, False, 8)
values = []


def draw(widget, ctx):
    w, h = widget.get_allocated_width(), widget.get_allocated_height()
    ctx.set_source_rgb(.07, .11, .14)
    ctx.paint()
    ctx.translate(w/2, h/2)
    scale = min(w, h)/340
    ctx.scale(scale, scale)
    for i, v in enumerate(values):
        angle = -math.pi/2 - i*math.tau/len(values)
        half = .46*math.tau/len(values)
        ctx.arc(0, 0, 86+36*v, angle-half, angle+half)
        ctx.arc_negative(0, 0, 40, angle+half, angle-half)
        ctx.close_path()
        ctx.set_source_rgb(*((1,.35,.19) if v >= 1 else (1,.73,.30) if v > 0 else (.74,.45,1) if v <= -1 else (.30,.74,.78) if v < 0 else (.53,.58,.60)))
        ctx.fill()
    ctx.set_source_rgb(.95,.95,.95)
    ctx.arc(0,0,86,0,math.tau)
    ctx.stroke()
    for x,y,label in [(-16,-138,"FRONT"),(-14,147,"REAR"),(-149,4,"L"),(140,4,"R"),(-14,4,"GRIP")]:
        ctx.move_to(x,y)
        ctx.show_text(label)


def update():
    global values
    while True:
        try:
            data = json.loads(sock.recv(8192))
        except BlockingIOError:
            break
        if not values:
            print("Tactile window connected to Webots", flush=True)
        values = data["pads"]
        status.set_text(data["status"])
        area.queue_draw()
    return True


area.connect("draw", draw)
GLib.timeout_add(60, update)
window.connect("destroy", Gtk.main_quit)
window.show_all()
Gtk.main()
