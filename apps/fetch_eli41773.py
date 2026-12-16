
from scs import *
from extensions.fetch import fetch_json
from browser import aio


def wrap(text, width=35):
    words = text.split()
    lines = []
    cur = ''

    for w in words:
        if len(cur) + len(w) + 1 > width:
            if cur:
                lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()

    if cur:
        lines.append(cur)

    return lines


async def load_fact(app):
    if app.loading:
        return

    app.loading = True
    app.error = None

    try:
        data = await fetch_json('https://catfact.ninja/fact')

        if isinstance(data, list):
            data = data[0]

        app.fact = data['fact']
        app.length = data.get('length', len(app.fact))
        app.lines = wrap(app.fact)

        app.history.append(app.fact)

    except Exception as e:
        app.error = 'Could not load cat fact.'

    app.loading = False


def onAppStart(app):
    app.width = 400
    app.height = 400

    app.fact = ''
    app.length = 0
    app.lines = []
    app.history = []

    app.loading = False
    app.error = None

    aio.run(load_fact(app))


def onKeyPress(app, key):
    if key in ('space', 'n', 'r'):
        if not app.loading:
            aio.run(load_fact(app))


def onMousePress(app, mouseX, mouseY):
    if not app.loading:
        aio.run(load_fact(app))


def redrawAll(app):
    drawRect(
        0, 0, 400, 400,
        fill=gradient(
            rgb(40, 30, 70),
            rgb(20, 15, 40),
            start='top'
        )
    )

    drawLabel(
        'Cat Facts API',
        200, 40,
        size=23,
        bold=True,
        fill=rgb(255, 210, 120)
    )

    drawLabel(
        'SPACE or click for a new fact',
        200, 68,
        size=11,
        fill=rgb(170, 160, 200)
    )

    if app.loading:
        drawLabel(
            'Asking the cats...',
            200, 200,
            size=18,
            fill='white'
        )
        return

    if app.error:
        drawLabel(
            app.error,
            200, 180,
            size=13,
            fill='red'
        )

        drawLabel(
            'Press SPACE to try again',
            200, 215,
            size=12,
            fill='white'
        )
        return

    y = 130

    for line in app.lines:
        if y > 330:
            break

        drawLabel(
            line,
            200, y,
            size=14,
            fill=rgb(235, 235, 255)
        )

        y += 25

    drawLabel(
        f'Length: {app.length} | Facts: {len(app.history)}',
        200, 375,
        size=11,
        fill=rgb(150, 150, 190)
    )


def main():
    runApp(width=400, height=400)


main()
