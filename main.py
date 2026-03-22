from kivy.config import Config
Config.set('graphics', 'width', 700)
Config.set('graphics', 'height', 700)

from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.properties import NumericProperty


class MiLayout(GridLayout):
    metodo = NumericProperty(1)
    
    def selecionar_metodo(self,boton):
        if boton.text == 'Metodo 1':
            self.metodo = 1
        else:
            self.metodo = 2    

    def calcular_roca(self):
        dato = float(self.ids.caja_entrada.text)
        if self.metodo == 1:
            if dato >= 250:
                resultado = 0.0367*dato + 5.8318
            elif dato >= 50:
                resultado = 0.0801*dato+1.4953
            elif dato >= 25:
                resultado = 0.1*dato+0.5
            elif dato >= 5:
                resultado = 0.075*dato+1.125
            elif dato >= 1:
                resultado = 0.25*dato+0.25
        elif self.metodo == 2:
            if dato >= 10: 
                resultado = 0.9168*dato+5.8318
            elif dato >= 2:
                resultado = 2*dato+1.5
            elif dato >= 1:
                resultado = 2.5*dato+0.5
        self.ids.caja_resultado.text = str(resultado)
          
    def calcular_rqd(self): 
            dato1 = float(self.ids.caja_entrada1.text)
            if dato1 >= 90:
                resultado1 = 0.15*dato1+5
            elif dato1 >= 75:
                resultado1 = 0.2336*dato1-2.5368
            elif dato1 >= 50:
                resultado1 = 0.1375*dato1+4.639
            elif dato1 >= 25:
                resultado1 = 0.2007*dato1+0.5217
            elif dato1 >= 16.5:
                resultado1 = 0.2169*dato1+0.0783
            elif dato1 >= 8.3:
                resultado1 = 0.2289*dato1-0.1167
            else:
                resultado1 = 0.2169*dato1-0.0036
#mostrar resultado
            self.ids.caja_resultado1.text = str(resultado1)
    def Espaciado_Discontinuidad(self):
            dato2 =float(self.ids.caja_entrada2.text)
            if dato2 >= 2000:
                resultado2 = 0.01*dato2
            elif dato2 >= 600:
                resultado2 = 0.0054*dato2+9.2857
            elif dato2 >= 200:
                resultado2 = 0.0088*dato2+7.2
            elif dato2 >= 60:
                resultado2 = 0.0179*dato2+5.4189
            elif dato2 >= 0:
                resultado2 = 0.1083*dato2+0.001
            self.ids.caja_resultado2.text = str(resultado2)
    def Agua_freatica(self):
            dato3 =float(self.ids.caja_entrada3.text)
            if dato3 >= 125:
                resultado3 = 0
            elif dato3 >= 25:
                resultado3 =-0.055*dato3+6.877
            elif dato3 >= 10:
                resultado3 =-0.2*dato3+10.5
            elif dato3 >= 1:
                resultado3 =-0.65*dato3+15
            self.ids.caja_resultado3.text = str(resultado3)
    def longitud_de_la_discontinuidad(self):
            dato4 =float(self.ids.caja_entrada4.text)
            if dato4 >= 20:
                resultado4 = 0.00001*dato4
            elif dato4 >= 10:
                resultado4 = 0.1498*dato4+2.9823
            elif dato4 >= 3:
                resultado4 = 0.2143*dato4+3.6629
            elif dato4 >= 1:
                resultado4 = 1.5*dato4+7.5
            elif dato4 < 1:
                resultado4=6
            self.ids.caja_resultado4.text = str(resultado4)
    
    def Espacio(self):  
            dato5 =float(self.ids.caja_entrada5.text)
            if dato5 == 0:
                resultado5 = 0
            elif dato5 < 0.1:
                resultado5 =-16.212*dato5+6.1579
            elif dato5 >= 3:
                resultado5 =-3.3333*dato5+5.8333
            elif dato5 >= 1:
                resultado5 =-0.6*dato5+3.1
            else :
                resultado5=0
            self.ids.caja_resultado5.text = str(resultado5)
            
    def Relleno_Grieta(self):  
        dato6 =float(self.ids.caja_entrada6.text)
        if dato6 == 1:
            resultado6 = 6*dato6
        elif dato6 == 2:
            resultado6 =-0.75*dato6+6.75
        elif dato6 == 3:
            resultado6 =-0.25*dato6+4.75
        elif dato6 == 4:
            resultado6 =-0.25*dato6+2.75
        elif dato6 == 5:
            resultado6 =-0.375*dato6+3.375
        self.ids.caja_resultado6.text = str(resultado6)  
             
    def Rugosidad(self):  
        dato7 =float(self.ids.caja_entrada7.text)
        if dato7 == 1:
            resultado7 =0
        elif dato7 == 2:
            resultado7 =0.34
        elif dato7 == 3:
            resultado7 =0.66
        elif dato7 == 4:
            resultado7 =1
        elif dato7 == 5:
            resultado7 =2
        elif dato7 == 6:
            resultado7 =3
        elif dato7 == 7:
            resultado7 =4
        elif dato7 == 8:
            resultado7 =5
        elif dato7 == 9:
            resultado7 =5.5
        elif dato7 == 10:
            resultado7=6
        self.ids.caja_resultado7.text = str(resultado7)
        
    def Intemperismo(self):  
        dato8 =float(self.ids.caja_entrada8.text)
        if dato8 == 1:
            resultado8 =6
        elif dato8 == 2:
            resultado8 =5.5
        elif dato8 == 3:
            resultado8 =5
        elif dato8 == 4:
            resultado8 =4
        elif dato8 == 5:
            resultado8 =3
        elif dato8 == 6:
            resultado8 =2
        elif dato8 == 7:
            resultado8 =1
        elif dato8 == 8:
            resultado8 =0.664
        elif dato8 == 9:
            resultado8 =0.037
        elif dato8 == 10:
            resultado8 = 0
        self.ids.caja_resultado8.text = str(resultado8)  
             
             
    def calcular_todo(self):
        try:
            self.calcular_roca()
            self.calcular_rqd()
            self.Espaciado_Discontinuidad()
            self.Agua_freatica()
            self.longitud_de_la_discontinuidad()
            self.Espacio()
            self.Relleno_Grieta()
            self.Rugosidad()
            self.Intemperismo()
        except:
            print("Faltan datos por llenar")
    
            
        

class MainApp(App):
    def build(self):
        return MiLayout()
   
if __name__ == '__main__':
    MainApp().run()
            