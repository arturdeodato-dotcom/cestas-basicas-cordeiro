import os
from urllib.parse import quote
import streamlit as st

st.set_page_config(page_title='Cestas Básicas Recife', page_icon='🛒')

NUMERO_WHATSAPP = '5581987638830'
CHAVE_PIX = '03468400403'
NOME_RECEBEDOR_PIX = 'Jackson da Costa Silva'

CESTAS = {
    'Cesta Pequena':{
        'preco':45.00,
        'imagem': 'cestas apenas/cesta_pequena.jpeg',
        'itens': 'Feijão 1Kg, Arroz 1Kg, Açúcar 1Kg, Farinha 1Kg, 2 Pacotes de flocão, 1 Bolacha Coquinho, 1 Leite(composto), 1 Cream cracker, 1 Macarrão'
    },
    'Cesta Média': {
        'preco': 70.00,
        'imagem': 'cestas apenas/cesta_media.jpeg',
        'itens': 'Feijao 1Kg , Arroz 1Kg, Açúcar 1 Kg, Farinha 1Kg, 1 Óleo, 1 Refrigerante(2 Litros), 1 Cream cracker, 1 Bolacha Coquinho, 1 Café solúvel, 1 Macarrão, 3 Flocão de milho, 1 Papel higiênico, Sal 1Kg',
    },
    'Cesta Média (Família)': {
        'preco': 150.00,
        'imagem': 'cestas apenas/cesta_de_150.jpeg',
        'itens': (
            'Feijao 2Kg, Arroz 3Kg, Açúcar 3Kg, Farinha 1Kg, 1 Óleo, 3 Flocão de milho, 1 Cream cracker, 1 Bolacha Coquinho, 2 Macarrão, 1 Refrigerante(2 Litros), 1 Café(Grande), 1 Doce, 2 Sardinhas, 1 Papel higiênico, Sal 1Kg')
    },
    'Cesta Grande(Com kit de limpeza)': {
        'preco': 360.00,
        'imagem': 'cestas apenas/cesta_de_360.jpeg',
        'itens': (
            'Feijao 5Kg, Arroz 5Kg, Açúcar 5Kg, 5 pacotes de flocão de milho, 3 pacotes de macarrão, Charque 1Kg, Farinha 2Kg, 2 pacotes de café G (250 g), 1 Bandeja de ovos (30 und), 2 Óleos G (900ml), 2 Creme dental G (90 g), 2 Potes de margarina( 250 g), 1 Bolacha Cream cracker, 1 Extrato de tomate, 1 Pacote de leite, 1 Vinagre, 1 Maço de fósforo, 2 Biscoitos Treloso, 1 Pacote de Biscoito Maria, 1 Goiabada (600g), Sal 1Kg/ Kit de Limpeza: 1 Água Sanitária, 1 Pacote de sabão em pó, 1 Pacote de sabão em barra (4 und), 1 Pacote de papel higiênico (4 und), 1 Pacote de esponja de aço, 1 Detergente, 2 Sabonetes, 1 Esponja de prato'
        ),
    },
}

FRETE_POR_BAIRRO = {
    'Cordeiro (retirada no local)': 0.00}


st.title('Cestas Básicas — Entrega na Região Metropolitana do Recife')
st.title('Fone/WhatsApp: (81)987638830')
link_zap = f'https://wa.me/{NUMERO_WHATSAPP}?text='
st.link_button('Clique para enviar mensagem no WhatsApp', link_zap, icon= ':material/chat:', type='primary')

subtotal = 0.0
quantidades = {}

for nome_cesta, dados in CESTAS.items():
    with st.container(border=True):
        col_foto, col_info = st.columns([1, 2])

        with col_foto:
            if os.path.exists(dados['imagem']):
                st.image(dados['imagem'], use_container_width=True)
            else:
                st.info('Foto em breve')

        with col_info:
            st.subheader(f'{nome_cesta} — R$ {dados["preco"]:.2f}')
            st.caption(dados['itens'])
            qtd = st.number_input(
                'Informe a quantidade que deseja',
                max_value=50000000000000,
                min_value=0,
                step=1,
                key=nome_cesta,
            )
            quantidades[nome_cesta] = qtd
            subtotal += qtd * dados['preco']

st.divider()
st.header('Entrega e dados do cliente')

bairro = st.selectbox('Bairro para entrega', list(FRETE_POR_BAIRRO.keys()))
frete = FRETE_POR_BAIRRO[bairro] if subtotal > 0 else 0.0
total = subtotal + frete

nome_cliente = st.text_input('Nome do cliente:')
endereco = st.text_input('Informe seu endereço (Rua, Número e Ponto de referência):')
forma_de_pagamento = st.selectbox(
    'Forma de pagamento',
    ['Pix', 'Dinheiro na entrega', 'Cartão (maquininha)'],
)

troco_para = ''
if forma_de_pagamento == 'Dinheiro na entrega':
    troco_para = st.text_input('Precisa de troco para quanto? (opcional, ex: R$ 100)')

if forma_de_pagamento == 'Pix':
    with st.container(border=True):
        st.markdown('**Chave Pix para pagamento (clique no ícone à direita para copiar):**')
        st.code(CHAVE_PIX, language=None)
        st.caption(f'Favorecido: {NOME_RECEBEDOR_PIX} • Envie o comprovante no WhatsApp junto com o pedido.')

st.write(f'Subtotal: **R$ {subtotal:.2f}** | Frete: **R$ {frete:.2f}**')
st.markdown(f'### Total: R$ {total:.2f}')

if st.button('Gerar pedido para WhatsApp', type='primary'):
    itens_escolhidos = [
        f'- {qtd}x {nome} (R$ {qtd * CESTAS[nome]["preco"]:.2f})'
        for nome, qtd in quantidades.items()
        if qtd > 0
    ]

    if not itens_escolhidos:
        st.warning('Escolha pelo menos uma cesta antes de finalizar.')
    elif not nome_cliente.strip() or not endereco.strip():
        st.warning('Preencha seu nome e endereço para entrega.')
    else:
        linha_troco = f'\nTroco para: {troco_para}' if troco_para.strip() else ''
        mensagem = (
            f'Olá! Quero fazer um pedido de cesta básica:\n'
            + '\n'.join(itens_escolhidos)
            + f'\n\nBairro: {bairro}'
            + f'\nEndereço: {endereco}'
            + f'\nCliente: {nome_cliente}'
            + f'\nPagamento: {forma_de_pagamento}'
            + linha_troco
            + f'\nSubtotal: R$ {subtotal:.2f}'
            + f'\nFrete: R$ {frete:.2f}'
            + f'\nTotal: R$ {total:.2f}'
        )
        link_zap = f'https://wa.me/{NUMERO_WHATSAPP}?text={quote(mensagem)}'
        st.success('Pedido montado! Clique no botão abaixo para enviar:')
        st.link_button('Enviar pedido no WhatsApp', link_zap)
        