class Veiculo:
    def __init__(self, marca_que_usuario_passou, modelo_que_o_usuario_passou):
        self.marca = marca_que_usuario_passou
        self.modelo = modelo_que_o_usuario_passou

    def mover():
        print("move 2 pessoas!")
    
class Carro (Veiculo):
    def __init__(self, marca_que_usuario_passou, modelo_que_o_usuario_passou, categoria):
        super().__init__(marca_que_usuario_passou, modelo_que_o_usuario_passou)
        self.categoria = categoria

    def mover():
        print("mover 5 pessoas!")

class Moto (Veiculo):
    def __init__(self, marca_que_usuario_passou, modelo_que_o_usuario_passou, cilindrada):
        super().__init__(marca_que_usuario_passou, modelo_que_o_usuario_passou)
        self.cilindrada = cilindrada


veiculo1 = Veiculo("ren","logan")
carro1 = Carro("")
print(veiculo1.marca)