from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Ellipse, Line
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

Window.clearcolor = (0.15, 0.15, 0.15, 1)

board = [
    [0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0],
    [0, 1, 0, 1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [2, 0, 2, 0, 2, 0, 2, 0],
    [0, 2, 0, 2, 0, 2, 0, 2],
    [2, 0, 2, 0, 2, 0, 2, 0]
]

turn = 2
selected = None


class Checkers(Widget):

    def init(self, **kwargs):
        super().init(**kwargs)
        self.bind(pos=self.draw, size=self.draw)
        self.draw()

    def draw(self, *args):
        self.canvas.clear()

        size = min(self.width / 8, self.height / 8)
        start_x = self.x + (self.width - size * 8) / 2
        start_y = self.y + (self.height - size * 8) / 2

        with self.canvas:
            for r in range(8):
                for c in range(8):
                    color = (0.94, 0.85, 0.71, 1) if (r+c)%2 == 0 else (0.47, 0.29, 0.16, 1)
                    Color(*color)
                    Rectangle(pos=(start_x+c*size, start_y+(7-r)*size), size=(size, size))

                    piece = board[r][c]

                    if piece:
                        Color(*( (0.08,0.08,0.08,1) if piece in (1,3) else (0.8,0.1,0.1,1) ))
                        Ellipse(
                            pos=(start_x+c*size+size*0.12,
                                 start_y+(7-r)*size+size*0.12),
                            size=(size*0.76,size*0.76)
                        )

                        Color(1,1,1,1)
                        Line(
                            circle=(start_x+c*size+size/2,
                                    start_y+(7-r)*size+size/2,
                                    size*0.38),
                            width=1.5
                        )

                        if piece in (3,4):
                            Color(1,1,1,1)
                            from kivy.graphics import Rectangle as Rect
                            # Dama belgisi o‘rniga markaziy belgi
                            Ellipse(
                                pos=(start_x+c*size+size*0.38,
                                     start_y+(7-r)*size+size*0.38),
                                size=(size*0.24,size*0.24)
                            )

                    if selected == (r,c):
                        Color(0,1,0,1)
                        Line(rectangle=(
                            start_x+c*size,
                            start_y+(7-r)*size,
                            size,size
                        ), width=3)

    def on_touch_down(self, touch):
        global selected, turn

        size = min(self.width/8, self.height/8)
        start_x = self.x+(self.width-size*8)/2
        start_y = self.y+(self.height-size*8)/2

        c = int((touch.x-start_x)//size)
        r = 7-int((touch.y-start_y)//size)

        if not (0 <= r < 8 and 0 <= c < 8):
            return True

        if selected is None:
            if board[r][c] in ((1,3) if turn==1 else (2,4)):
                selected = (r,c)
        else:
            r1,c1 = selected
            piece = board[r1][c1]
            dr,dc = r-r1,c-c1

            if board[r][c] == 0 and abs(dr)==abs(dc) and abs(dr) in (1,2):
                valid = True

                if abs(dr)==1:
                    if piece in (2,4) and dr != -1: valid=False
                    if piece in (1,3) and dr != 1: valid=False

                if abs(dr)==2:
                    mr,mc=(r+r1)//2,(c+c1)//2
                    middle=board[mr][mc]

                    if middle==0 or middle in (piece,piece-1) and piece in (1,2) or middle in (piece,piece+1) and piece in (3,4):
                        valid=False

                    if valid:
                        board[mr][mc]=0

                if valid:
                    board[r][c]=piece
                    board[r1][c1]=0