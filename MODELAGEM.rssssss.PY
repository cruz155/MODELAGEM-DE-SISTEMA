from diagrams import Diagram, Cluster
from diagrams.custom import Custom
from diagrams.onprem.client import User
from diagrams.programming.language import Python

# Criando o diagrama com um visual moderno
with Diagram("Sistema de Delivery - ComidaFacil", show=False, direction="LR"):
    
    # Atores (utilizando ícones de usuários)
    user = User("Usuário")
    cliente = User("Cliente")
    atendente = User("Atendente")
    entregador = User("Entregador")
    gerente = User("Gerente")
    admin = User("Administrador")

    # Sistema como um Cluster
    with Cluster("ComidaFacil"):
        login = Custom("Fazer Login", "")
        pedido = Custom("Fazer Pedido", "")
        status_ped = Custom("Status Pedido", "")
        status_ent = Custom("Status Entrega", "")
        relat = Custom("Relatórios", "")
        ocorr = Custom("Analisar Ocorrências", "")

    # Conexões
    user >> login
    cliente >> pedido
    atendente >> status_ped
    entregador >> status_ent
    gerente >> relat
    admin >> ocorr