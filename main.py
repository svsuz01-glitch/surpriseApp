from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.graphics import Color, Ellipse, Rectangle, Mesh
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
import random
import math
import os

def create_builtin_sound():
    filename = "ding.wav"
    if not os.path.exists(filename):
        try:
            import struct
            sample_rate = 11025
            duration = 0.15  
            num_samples = int(sample_rate * duration)
            
            with open(filename, "wb") as f:
                f.write(b"RIFF")
                f.write(struct.pack("<I", 36 + num_samples * 2))
                f.write(b"WAVEfmt ")
                f.write(struct.pack("<IHHIIHH", 16, 1, 1, sample_rate, sample_rate * 2, 2, 16))
                f.write(b"data")
                f.write(struct.pack("<I", num_samples * 2))
                for i in range(num_samples):
                    t = float(i) / sample_rate
                    value = int(32767 * math.sin(2 * math.pi * 800 * t) * math.exp(-t * 20))
                    f.write(struct.pack("<h", value))
        except:
            pass
    return filename

sound_file = create_builtin_sound()

class BeautifulGift(Widget):
    def __init__(self, **kwargs):
        super(BeautifulGift, self).__init__(**kwargs)
        
        # Боркунии бехатари садои тугма
        self.sound = None
        try:
            if os.path.exists(sound_file):
                self.sound = SoundLoader.load(sound_file)
        except:
            pass
        
        # 1. Сарлавҳаи боло
        self.top_label = Label(
            text="[b][color=#FFF000]ПАДАРҶОНИ АЗИЗАМ[/color][/b]",
            font_size='34sp',
            markup=True,
            font_name="Roboto",
            halign='center'
        )
        
        # 2. Матнҳои марказӣ
        self.messages = [
            "[color=#FFFFFF]Ман Шуморо аз ҷон бештар дӯст медорам![/color]",
            "[color=#FFE4B5]Барои тамоми ғамхориҳоятон ташаккур, ТАКЯГОҲИ ман![/color]",
            "[color=#FFFFFF]Агар гоҳе Шуморо хафа карда бошам, маро бубахшед...[/color]",
            "[color=#FFE4B5]Шумо беҳтарин устод ва тарбиятгар дар дунё ҳастед![/color]",
            "[color=#FF3366][b]Бо эҳтироми беандоза,\nфарзанди Шумо Сиддиқҷон![/b][/color]"
        ]
        self.msg_index = 0
        
        self.center_label = Label(
            text=self.messages[self.msg_index],
            font_size='25sp',
            bold=True,
            markup=True,
            font_name="Roboto",
            halign='center',
            valign='middle'
        )
        
        self.add_widget(self.top_label)
        self.add_widget(self.center_label)
        
        self.space_stars = []
        self.current_heart_scale = 0.0  
        self.heart_angle = 0.0
        
        Clock.schedule_interval(self.update, 1.0 / 60.0)

    def init_real_space(self):
        self.space_stars = []
        for _ in range(260):
            self.space_stars.append({
                'x': random.uniform(0, self.width),
                'y': random.uniform(0, self.height),
                'size': random.choice([0.8, 1.2, 1.8, 2.5]),
                'color': random.choice([
                    [0.95, 0.96, 1.0], [1.0, 0.98, 0.90], [0.85, 0.90, 1.0]
                ]),
                'phase': random.uniform(0, 6.2),
                'glow_speed': random.uniform(0.01, 0.04)
            })

    def get_heart_vertices(self, cx, cy, scale):
        vertices = [cx, cy, 0, 0]
        indices = []
        steps = 80
        for i in range(steps + 1):
            t = (i / steps) * 2 * math.pi
            x = 16 * (math.sin(t) ** 3)
            y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
            vertices.extend([cx + x * scale, cy + y * scale, 0, 0])
            indices.append(i + 1)
        indices.append(1)
        return vertices, indices

    def update(self, dt):
        speed_factor = dt * 60.0 
        
        if not self.space_stars and self.width > 100:
            self.init_real_space()

        self.canvas.before.clear()
        with self.canvas.before:
            Color(0.01, 0.005, 0.02, 1)  
            Rectangle(pos=self.pos, size=self.size)
            
            for s in self.space_stars:
                s['phase'] += s['glow_speed'] * speed_factor
                star_alpha = 0.2 + 0.75 * (0.5 + 0.5 * math.sin(s['phase']))
                Color(s['color'][0], s['color'][1], s['color'][2], star_alpha)
                Ellipse(pos=(s['x'], s['y']), size=(s['size'], s['size']))
            
            if self.msg_index == len(self.messages) - 1:
                cx = self.width * 0.5  
                cy = self.height * 0.22  
                target_max_scale = self.width * 0.013  
                
                if self.current_heart_scale < target_max_scale:
                    self.current_heart_scale += (target_max_scale - self.current_heart_scale) * 0.06 * speed_factor
                
                self.heart_angle += 0.04 * speed_factor
                pulse_factor = 1 + 0.05 * math.sin(self.heart_angle)
                final_scale = self.current_heart_scale * pulse_factor
                
                v, ind = self.get_heart_vertices(cx, cy, final_scale)
                Color(1, 0.15, 0.32, 1)
                Mesh(vertices=v, indices=ind, mode='triangle_fan')

        # Танзими устувори матнҳо мувофиқи андозаи экран
        self.top_label.size = (self.width - 40, self.height * 0.1)
        self.top_label.text_size = (self.width - 40, None)
        self.top_label.center_x = self.width * 0.5
        self.top_label.top = self.height * 0.92
        
        self.center_label.size = (self.width - 60, self.height * 0.4)
        self.center_label.text_size = (self.width - 60, None)
        self.center_label.center_x = self.width * 0.5
        self.center_label.center_y = self.height * 0.56  

    def on_touch_down(self, touch):
        self.msg_index = (self.msg_index + 1) % len(self.messages)
        self.center_label.text = self.messages[self.msg_index]
        
        if self.msg_index != len(self.messages) - 1:
            self.current_heart_scale = 0.0  
            
        if self.sound:
            try:
                self.sound.play()
            except:
                pass
        return True

class ModarGiftApp(App):
    def build(self):
        self.bg_music = None
        # Кӯшиши боркунии мусиқӣ бо дастгирии форматҳои mp3 ва wav
        for ext in ["background.wav", "background.mp3"]:
            if os.path.exists(ext):
                try:
                    self.bg_music = SoundLoader.load(ext)
                    if self.bg_music:
                        self.bg_music.loop = True
                        self.bg_music.volume = 0.6
                        self.bg_music.play()
                        break
                except:
                    self.bg_music = None
        
        return BeautifulGift()

    def on_pause(self):
        if self.bg_music:
            try:
                self.bg_music.stop()
            except:
                pass
        return True

    def on_resume(self):
        if self.bg_music:
            try:
                self.bg_music.play()
            except:
                pass

    def on_stop(self):
        if self.bg_music:
            try:
                self.bg_music.stop()
            except:
                pass

if __name__ == '__main__':
    ModarGiftApp().run()
