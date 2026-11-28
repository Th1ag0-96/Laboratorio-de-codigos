import turtle

tela = turtle.Screen()
tela.title("Teste Turtle")
tela.bgcolor("black")
tela.setup(width=600, height=600)

t = turtle.Turtle()
t.color("green")
t.shape("square")
t.forward(100)

tela.exitonclick()
