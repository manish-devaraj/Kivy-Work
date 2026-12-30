from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.stacklayout import StackLayout
from kivy.metrics import dp
from kivy.properties import StringProperty,BooleanProperty










class WidgetExample(GridLayout):
    my_text =StringProperty("0")
    count=0
    count_enable = BooleanProperty(False)
    # slider_value =StringProperty("0")
    # slider_value_enable =BooleanProperty(False)
    text_input_str =StringProperty("foll")



    def on_click(self):
        
        print("cliked")
        print(self.count)
        if self.count_enable:
            self.count += 1
            self.my_text=str(self.count)
       
    def on_click_toggle(self,w):
        
        print("toggled :" + w.state)
        if w.state ==  "normal":
            w.text = "OFF"
            self.count_enable=False

        else:
            w.text="on" 
            self.count_enable=True
    def on_click_switch(self,w):
        print("switch :"+str(w.active))
        # if w.active:
        #     self.slider_value_enable=True
        # else:
            # self.slider_value_enable=False    
    # def on_slider(self,w):
    #     print("value "+str(int(w.value)))
    def on_text_validate(self,w):
        self.text_input_str=w.text


        

              
        

class StackLayoutExample(StackLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
       
        for i in range(0,300):
            size=dp(100)
            b1 = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
            self.add_widget(b1)

class GridLayoutExample(GridLayout):
    pass

class AnchorLayoutExample(AnchorLayout):
    pass
class BoxLayoutExample(BoxLayout):
    pass
    # def __init__(self, **kwargs):
    #     super().__init__(**kwargs)
    #     self.orientation="vertical"

    #     b1 = Button(text="A")
    #     b2 = Button(text="B")
    #     b3 = Button(text="C")
    #     b4 = Button(text="D")
    #     self.add_widget(b1)
    #     self.add_widget(b2)
    #     self.add_widget(b3)
    #     self.add_widget(b4)






class Main(Widget):
    pass

class TheLabApp(App):
    pass

TheLabApp().run()