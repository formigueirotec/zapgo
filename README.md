# 📱 ZapGo — Automação de Envio em Massa pelo WhatsApp Web

ZapGo é um script Python que automatiza o envio de mensagens (e imagens opcionais) para uma lista de contatos via WhatsApp Web, simulando comportamento humano para reduzir o risco de bloqueios.

---

## ✅ Pré-requisitos

- Windows 10/11
- Python 3.8+
- Microsoft Edge instalado
- Conta ativa no WhatsApp

---

## 📦 Instalação das Dependências

```bash
pip install selenium pillow pywin32
```

Você também precisará do **Microsoft Edge WebDriver** compatível com a versão do seu Edge:

1. Verifique sua versão do Edge em `edge://settings/help`
2. Baixe o driver correspondente em: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/
3. Coloque o `msedgedriver.exe` em uma pasta no PATH do sistema (ex: `C:\Windows\System32`)

---

## 📁 Estrutura necessária

```
zapgo.py
contatos.txt       ← arquivo com os números de telefone
imagem.jpg         ← imagem opcional a ser enviada
```

---

## 📋 Formato do arquivo de contatos (`.txt`)

Cada linha deve conter **um número** com código do país e DDD, sem espaços ou traços:

```
+5511999999999
+5521988888888
+5531977777777
```

> ⚠️ O `+` antes do código do país é obrigatório.

---

## 🚀 Como usar

### 1. Execute o script

```bash
python zapgo.py
```

### 2. Informe o caminho do arquivo `.txt` com os números

```
Caminho do arquivo .txt com os números: C:\Users\voce\contatos.txt
```

### 3. Informe o caminho da imagem (opcional)

```
Caminho da imagem (deixe em branco para não enviar): C:\Users\voce\imagem.jpg
```
> Deixe em branco e pressione `Enter` para enviar apenas texto.

### 4. Digite as mensagens a serem enviadas

```
Mensagem: Olá! Tudo bem?
Mensagem: Segue nossa oferta especial para você!
Mensagem:          ← (Enter em branco para parar)
```

> Você pode cadastrar **várias mensagens**. Elas serão enviadas em sequência para cada contato.

### 5. Confirme o envio

```
Serão enviadas 2 mensagem(s) para 50 número(s).
Confirmar? (s/n): s
```

### 6. Escaneie o QR Code do WhatsApp Web

O Edge será aberto automaticamente com o WhatsApp Web. Escaneie o QR Code com seu celular e pressione `Enter` no terminal para iniciar os envios.

---

## ⚙️ Comportamentos automáticos

| Recurso | Descrição |
|---|---|
| **Digitação humanizada** | Cada caractere é digitado com delay aleatório |
| **Esperas aleatórias** | Pausas variáveis entre ações para simular uso real |
| **Pausa a cada 10 contatos** | Pausa de 30 a 60 segundos para evitar bloqueio |
| **Ordem de envio** | Segue a ordem do arquivo `.txt` |
| **Imagem + texto** | A imagem é enviada primeiro, depois as mensagens de texto |

---

## ⚠️ Avisos importantes

- **Use com responsabilidade.** O envio em massa de mensagens não solicitadas viola os [Termos de Serviço do WhatsApp](https://www.whatsapp.com/legal/terms-of-service) e pode resultar no **banimento permanente** da sua conta.
- Números inválidos ou que não têm WhatsApp podem causar erros ou travamentos no script.
- Mantenha o computador ativo e não minimize o Edge durante o processo.
- O script **não funciona em Mac ou Linux** por depender de `win32clipboard`.

---

## 🐛 Problemas comuns

| Problema | Solução |
|---|---|
| `msedgedriver` não encontrado | Certifique-se de que o driver está no PATH e é compatível com sua versão do Edge |
| Elemento não encontrado (XPATH) | O WhatsApp Web pode ter atualizado sua interface; verifique os seletores |
| Imagem não colada | Confirme que o caminho da imagem está correto e o formato é suportado (JPG, PNG) |
| Script trava em um número | O número pode não ter WhatsApp; interrompa com `Ctrl+C` e remova o número da lista |

---

## 📄 Licença

Uso pessoal. Adapte conforme necessário, mas use com ética e responsabilidade.
