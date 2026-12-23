from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.app import StringProperty
from kivy.utils import platform

from kivy.uix.popup import Popup
from kivy.uix.button import Button
from kivy.uix.label import Label

from plyer import filechooser

import exifread

class OutputView(BoxLayout):
    model_name = StringProperty("No Image Loaded")
    shutter_output = StringProperty("0")

class FilePickerView(BoxLayout):
    file_path = StringProperty("")

class MainLayout(BoxLayout):
    pass

class ShutterActApp(App):
    def build(self):
        root = Builder.load_file("main.kv")
        return root
        
    def on_open_press(self, *args):
        filechooser.open_file(
            title="Pick an Image",
            on_selection=self.on_selection_image,
            )
    
    def check_shutter_count(self, *args):
        image_path = self.root.ids.file_picker_view.file_path
        if image_path:
            self.get_shutter_count(image_path)
    
    def get_shutter_count(self, filepath):
        try:
            with open(filepath, 'rb') as f:
                tags = exifread.process_file(f, details=True)

            # Common MakerNote tags where brands store shutter count
            shutter_tags = [
                'MakerNote ShutterCount',       # Nikon, Pentax
                'MakerNote TotalShutterReleases',
                'MakerNote ImageCount',         # Sony
                'EXIF ShutterCount',
                'Image ShutterCount'
            ]

            count = None
            found_tag = ""

            for tag in shutter_tags:
                if tag in tags:
                    count = tags[tag]
                    found_tag = tag
                    break

            camera_model = tags.get('Image Model', 'Unknown Camera')

            if count:
                self.output_view.model_name = str(camera_model)
                self.output_view.shutter_output = str(count)
            else:
                Popup(title="Shutter Count Not Found",
                      content=BoxLayout(orientation='vertical', children=[
                          BoxLayout(size_hint_y=None, height=40, children=[
                              Label(text="Shutter count not found in EXIF data."),
                          ]),
                          Button(text="OK", size_hint_y=None, height=40, on_release=lambda x: popup.dismiss())
                      ])).open()
                self.output_view.model_name = str(camera_model)
                self.output_view.shutter_output = "Shutter count not found"

        except Exception as e:
            Popup(title="Error!",
                content=BoxLayout(orientation='vertical', children=[
                    BoxLayout(size_hint_y=None, height=40, children=[
                        Label(text=f"Error reading file:\n{str(e)}"),
                    ]),
                    Button(text="OK", size_hint_y=None, height=40, on_release=lambda x: popup.dismiss())
                ])).open()
    
    def on_selection_image(self, selection):
        if selection:
            self.root.ids.file_picker_view.file_path = selection[0]

if __name__ == "__main__":
    ShutterActApp().run()
    