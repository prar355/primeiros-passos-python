produtos = {
    "1": {"nome": "arroz 5kg", "preco": 25.90, "estoque": 10},
    "2": {"nome": "feijão preto 1kg", "preco": 15.00, "estoque": 19},
    "3": {"nome": "farinha 3kg", "preco": 8.00, "estoque": 9},
    "4": {"nome": "salgadinho guiao enaldinho", "preco": 16.00, "estoque": 25},
    "5": {"nome": "refri sabor resenha 2L", "preco": 42.67, "estoque": 99}
}

carrinho = []

def mostrar_produtos():
    print("\n================ PRODUTOS DISPONÍVEIS ================")
    print(f"{'Cód':<5} | {'Produto':<28} | {'Preço':<10} | {'Estoque'}")
    print("-" * 60)
    for codigo, info in produtos.items():
        print(f"{codigo:<5} | {info['nome']:<28} | R$ {info['preco']:<7.2f} | {info['estoque']} un.")
    print("-" * 60)

def caixa():
    total = 0.0
    saldo = 100.00 
    while True:
        mostrar_produtos()
        codigo = input("Digite o CÓDIGO do produto (ou 'fim' para fechar a compra): ").strip().lower()
        
        if codigo == 'fim':
            break
            
        if codigo not in produtos:
            print("❌ Código inválido! Tente novamente.")
            continue
            
        produto = produtos[codigo]
        
        if produto["estoque"] <= 0:
            print(f"❌ Desculpe, {produto['nome']} está sem estoque!")
            continue
            
        try:
            qtd = int(input(f"Quantas unidades de {produto['nome']}? "))
            if qtd <= 0:
                print("❌ A quantidade precisa ser maior que zero.")
                continue
            if qtd > produto["estoque"]:
                print(f"❌ Estoque insuficiente! Temos apenas {produto['estoque']} unidades.")
                continue
        except ValueError:
            print("❌ Digite apenas números inteiros para a quantidade.")
            continue
            
        subtotal = produto["preco"] * qtd
        if subtotal > saldo:
            print("ta duro dorme")
            continue
        total += subtotal
        saldo=-subtotal
        print(f"saldo restante:{saldo:.2f}")
        carrinho.append({"nome": produto["nome"], "qtd": qtd, "subtotal": subtotal})
        print(f"✅ Adicionado: {qtd}x {produto['nome']} (R$ {subtotal:.2f})")
        produto["estoque"] -= qtd

    if not carrinho:
        print("\nCarrinho vazio. Até a próxima!")
        return

    print("\n================= RESUMO DA COMPRA =================")
    for item in carrinho:
        print(f"{item['qtd']}x {item['nome']:<28} -> R$ {item['subtotal']:.2f}")
    print(f"\nTOTAL A PAGAR: R$ {total:.2f}")

    while True:
        try:
            pago = float(input("Valor pago pelo cliente (R$): ").replace(",", "."))
            if pago < total:
                print(f"❌ Valor insuficiente! Faltam R$ {total - pago:.2f}")
            else:
                troco = pago - total
                print(f"💰 Troco: R$ {troco:.2f}")
                print("✅ Compra finalizada com sucesso! Obrigado!")
                break
        except ValueError:
            print("❌ Digite um valor numérico válido.")

if __name__ == "__main__":
    print("🛒 BEM-VINDO AO MERCADINHO 🛒")
    caixa()