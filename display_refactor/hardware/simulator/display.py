
import tkinter as tk
from PIL import Image, ImageTk
from queue import Queue
import numpy

class Display:
    image_queue = Queue()

    def __init__(self, width=800, height=480, scale=1):
        self.width = width
        self.height = height
        self.scale = scale

        self.root = tk.Tk()

        self.label = tk.Label(self.root)
        self.label.pack()

        self._photo = None
        # self.queue_image(Image.open("test.jpeg")) 
        self.check_queue()

    def queue_image(self, image):
        self.image_queue.put(image)

    def show(self, image: Image.Image):
        print("UPDATING IMAGE")

        image = image.resize(
            (
                int(self.width * self.scale),
                int(self.height * self.scale),
            ),
            Image.Resampling.NEAREST,
        )
        image = self.quantize_image(image)
        self._photo = ImageTk.PhotoImage(image)
        self.label.configure(image=self._photo)

    def run(self):
        self.root.mainloop()

    def bind_event_listener(self, event_name, callback):
        self.root.bind(event_name, callback)

    def check_queue(self):
        if not self.image_queue.empty():
            image = self.image_queue.get_nowait()
            self.show(image)
        self.root.after(50, self.check_queue)

    DESATURATED_PALETTE = [
        (0, 0, 0),
        (255, 255, 255),
        (255, 255, 0),
        (255, 0, 0),
        (0, 0, 255),
        (0, 255, 0),
    ]

    SATURATED_PALETTE = [
        (0, 0, 0),
        (161, 164, 165),
        (208, 190, 71),
        (156, 72, 75),
        (61, 59, 94),
        (58, 91, 70),
    ]


    def quantize_image(self, image, saturation=0.5):
        if not 0.0 <= saturation <= 1.0:
            raise ValueError("saturation must be between 0 and 1")

        palette = []
        dither = Image.Dither.FLOYDSTEINBERG

        for saturated, desaturated in zip(
            self.SATURATED_PALETTE,
            self.DESATURATED_PALETTE,
        ):
            for s, d in zip(saturated, desaturated):
                palette.append(
                    int(s * saturation + d * (1 - saturation))
                )

        palette_image = Image.new("P", (1, 1))
        palette_image.putpalette(palette)

        if image.mode == "P":
            palette = numpy.array(self.DESATURATED_PALETTE, dtype=numpy.uint8).flatten().tobytes()
            palette_image.putpalette(palette)

            if not image.palette.colors:
                image.putpalette(palette)

            if len(image.palette.colors) == 6:
                dither = Image.Dither.NONE
        else:
            palette = self._palette_blend(saturation)
            palette_image.putpalette(palette)

        image = image.convert("RGB").quantize(6, palette=palette_image, dither=dither)

        return image

    def _palette_blend(self, saturation, dtype="uint8"):
        saturation = float(saturation)
        palette = []
        for i in range(6):
            rs, gs, bs = [c * saturation for c in self.SATURATED_PALETTE[i]]
            rd, gd, bd = [c * (1.0 - saturation) for c in self.DESATURATED_PALETTE[i]]
            if dtype == "uint8":
                palette += [int(rs + rd), int(gs + gd), int(bs + bd)]
            if dtype == "uint24":
                palette += [(int(rs + rd) << 16) | (int(gs + gd) << 8) | int(bs + bd)]
        return palette