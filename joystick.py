from kivy.animation import Animation
from kivy.uix.screenmanager import Screen
from kivy.core.window import Window
from kivy.clock import Clock

from pidev.kivy.ImageButton import ImageButton
from pidev.Joystick import Joystick

import pygame

try:
    joy = Joystick(0, False)
except pygame.error as e:
    print("No joystick connected, please connect and try again.")

class JoystickScreen(Screen):
    def on_enter(self):
        Clock.schedule_interval(self.joy_update, 0.05)

    def on_leave(self):
        Clock.unschedule(self.joy_update)

    def joy_update(self, dt=None):
        print("Call to joy_update")
        x_val, y_val = joy.get_both_axes()
        self.ids.x.text = "X: " + str(round(x_val, 3))
        self.ids.y.text =  "Y: " + str(round(y_val, 3))
        self.ids.penguin_button.center_x += x_val * Window.size[0] * .025
        self.ids.penguin_button.center_y -= y_val * Window.size[1] * .025
        self.check_buttons_clicked()

    def check_buttons_clicked(self):
        pressed = [str(num) for num in range(10) if joy.get_button_state(num)]
        self.ids.buttons_pressed_text.text = "".join(pressed) if pressed else "No Buttons Pressed"

    def switch_screen_main(self):
        print("Call to switch_screen_main")
        self.ids.penguin_button.press_count += 1

        if self.ids.penguin_button.press_count % 2 == 0:
            self.manager.current = 'main'
        else:
            anim = Animation(size=Window.size, t='in_quad')
            anim += Animation(size=(50, 50), t='in_quad')
            anim.start(self.ids.penguin_button)

