"""A radial tactile surface. Sector zero faces forward, positive angles face left."""
import math


def displacement(proximity, drive, observed, clearance):
    if observed and drive > 0:
        return 1.0 if drive >= 1 else min(0.9, 0.15 + 0.75 * drive)
    return -0.65 if clearance else 0.0


def color(value):
    if value <= -1:
        return 0xBD73FF
    if value >= 1:
        return 0xFF633B
    if value > 0:
        return 0xFFC15A
    return 0x56BECA if value < 0 else 0x89959A


class HandleView:
    def __init__(self, robot, count):
        self.screen = robot.getDevice("Tactile handle")
        children = robot.getFromDef("HANDLE").getField("children")
        self.pads = []
        self.count = count
        for i in range(count):
            angle = i * math.tau / count
            edges = (angle - 0.46 * math.tau / count, angle + 0.46 * math.tau / count)
            unit = [(math.cos(a), math.sin(a)) for a in edges]
            vertices = [(r*x, r*y, z) for z in (-0.012, 0.012)
                        for r in (0.032, 0.072) for x, y in unit]
            points = ', '.join(f'{x} {y} {z}' for x,y,z in vertices)
            children.importMFNodeFromString(-1, f"""Shape {{
              appearance PBRAppearance {{ roughness 0.9 metalness 0 }}
              geometry IndexedFaceSet {{ coord Coordinate {{ point [ {points} ] }}
                coordIndex [ 4 6 7 5 -1 0 1 3 2 -1 0 2 6 4 -1 1 5 7 3 -1 2 3 7 6 -1 0 4 5 1 -1 ] }}
            }}""")
            shape = children.getMFNode(-1)
            coord = shape.getField("geometry").getSFNode().getField("coord").getSFNode()
            paint = shape.getField("appearance").getSFNode().getField("baseColor")
            self.pads.append((unit, coord.getField("point"), paint))
        self.previous = [None] * count

    def draw(self, values):
        d = self.screen
        d.setColor(0x14232B)
        d.fillRectangle(0, 0, d.getWidth(), d.getHeight())
        cx, cy = 130, 109
        for i, (value, (unit, points, paint)) in enumerate(zip(values, self.pads)):
            rgb = color(value)
            if value != self.previous[i]:
                radius = 0.072 + 0.035 * value
                for j, (x,y) in enumerate(unit):
                    for layer,z in enumerate((-0.012, 0.012)):
                        points.setMFVec3f(2 + j + 4 * layer, [radius*x, radius*y, z])
                paint.setSFColor([((rgb >> shift) & 255)/255 for shift in (16,8,0)])
                self.previous[i] = value
            outer = 48 + 26 * value
            outline = [(cx-r*y, cy-r*x) for r, edge in ((23,0),(outer,0),(outer,1),(23,1))
                       for x,y in [unit[edge]]]
            d.setColor(rgb)
            d.fillPolygon([round(p[0]) for p in outline], [round(p[1]) for p in outline])
        d.setColor(0xFFFFFF)
        d.drawOval(cx, cy, 48, 48)
        d.drawText("GRIP", cx-14, cy-7)
        d.drawText("FRONT", cx-20, 12)
        d.drawText("REAR", cx-16, 184)
        d.drawText("L", 18, cy-6)
        d.drawText("R", 235, cy-6)
        for j,(label,v) in enumerate([("Bump",0.5),("Urgent",1),("Step",-1),("Clear",-0.65),("Unknown",0)]):
            d.setColor(color(v))
            d.drawText(label, 3+j*51, 207)
