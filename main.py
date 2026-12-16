from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.app import StringProperty
from plyer import filechooser

class OutputView(BoxLayout):
    model_name = StringProperty("No Image Loaded")
    shutter_output = StringProperty("0")

class MainLayout(BoxLayout):
    pass

class ShutterActApp(App):
    def build(self):
        root = Builder.load_file("main.kv")
        return root
        
    def on_open_press(self, *args):
        filechooser.open_file(on_selection=self.on_selection_image)
        
    def on_selection_image(self, selection):
        if selection:
            pass

if __name__ == "__main__":
    ShutterActApp().run()
    