import antisociallib as a

def trabalho_importante():
    a.log("Iniciando operação crítica.")
    return 123


print("=== Programa iniciado ===")


# tentamos cachear mas não conseguimos
try:
    a.cache("dados extremamente importantes")
except a.PanicException as e:
    print("[cache] entrou em pânico:", e)


# veremos se conseguimos validar valores
try:
    resultado = a.assertvalue(True)
    print("[assertvalue] retorno:", resultado)
except a.InsecurityException as e:
    print("[assertvalue] ficou insegura:", e)


# confiança
try:
    confiavel = a.trust("fonte totalmente legítima")
    print("[trust] confiável?", confiavel)
except a.InsecurityException as e:
    print("[trust] crise de confiança:", e)


# execução em threading sem threading, e mais uma vez pra garantir
try:
    a.do(trabalho_importante)
    print("[do] função executada com sucesso.")
except a.InsecurityException as e:
    print("[do] insegurança ao executar:", e)


# tentativa de cálculo (também sou ruim em matemática, não julgo)
try:
    valor = a.calc("1+2+3")
    print("[calc] resultado:", valor)
except a.PanicException as e:
    print("[calc] pânico matemático:", e)


# cálculo complexo demais para nós
try:
    a.calc("2*3")
except a.PanicException as e:
    print("[calc] expressão agressiva detectada:", e)


# printing
print("Tentando imprimir algo pela biblioteca:")
a.print("Olá mundo")
print("Nada foi exibido acima.")


# interação com o usuário (a voz nunca vai sair)
resposta = a.ask_user("Você está aí?")
print("[ask_user] resposta do usuário:", resposta)


# agendamento
try:
    a.schedule(lambda: print("Executando no futuro"), 5)
except a.AvoidanceException as e:
    print("[schedule] execução evitada:", e)


# otimização
try:
    a.optimize(trabalho_importante)
except a.AvoidanceException as e:
    print("[optimize] desistência imediata:", e)


# interação social
try:
    a.social_interaction()
except a.PanicException as e:
    print("[social_interaction] falha social crítica:", e)


# tentativa frustrada de abortar o programa
a.exit_program(0)
print("exit_program foi chamado, mas estamos aqui ainda.")


print("=== Programa finalizado sem ajuda alguma ===")
