import cv2

# Função vazia necessária para o trackbar do OpenCV
def nothing(x):
    pass

# 1. Inicia a captura da webcam (o número 0 indica a câmera padrão)
cap = cv2.VideoCapture(0)

# Cria as janelas onde as imagens serão exibidas
cv2.namedWindow('Imagem em Tempo Real')

# 2. Cria a barra de rolagem (Trackbar) na janela
# Parâmetros: Nome da barra, Janela onde vai ficar, Valor inicial, Valor máximo, Função de callback
cv2.createTrackbar('Limite (Threshold)', 'Imagem em Tempo Real', 127, 255, nothing)

print("Pressione a tecla 'q' na janela do vídeo para sair do programa.")

while True:
    # Captura o frame da webcam
    sucesso, frame = cap.read()
    
    if not sucesso:
        print("Não foi possível acessar a câmera.")
        break

    # 3. Converte a imagem colorida para Escala de Cinza
    # Isso é necessário porque o threshold básico funciona em imagens de um único canal (0 a 255)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 4. Lê o valor atual da barra de rolagem
    valor_limite = cv2.getTrackbarPos('Limite (Threshold)', 'Imagem em Tempo Real')

    # 5. Aplica o Threshold
    # Tudo que for MAIOR que o 'valor_limite' vira branco (255)
    # Tudo que for MENOR ou IGUAL vira preto (0)
    _, imagem_binaria = cv2.threshold(gray, valor_limite, 255, cv2.THRESH_BINARY)

    # Exibe as imagens
    cv2.imshow('Imagem Original (Cinza)', gray)
    cv2.imshow('Imagem em Tempo Real', imagem_binaria)

    # Aguarda 1 milissegundo e verifica se a tecla 'q' foi pressionada para sair
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Limpa a memória e fecha as janelas
cap.release()
cv2.destroyAllWindows()