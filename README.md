# salao-henderson-reis
Salão Henderson Reis | Website institucional premium, autoridade profissional, tradição em Valinhos e agendamento via WhatsApp. Engenharia e desenvolvimento OLEGARIO TECH.

## OT Beauty Pro V0.1 · Royal Cinematic Signature

Demonstração para revisão comercial. O HTML estático funciona direto do disco. Para simular o endereço do GitHub Pages, rode `python3 -m http.server 8811 --bind 127.0.0.1` na pasta imediatamente acima do repositório e abra [a prévia local](http://127.0.0.1:8811/salao-henderson-reis/). Não há dependências de execução, coleta de dados, formulários ou mapa incorporado.

### Edição

- Edite o conteúdo e os componentes em `index.html`. Os caminhos são relativos. O HTML entregue já contém os links de contato e funciona sem JavaScript.
- Altere o número, as mensagens, a marca ou os destinos do Google em `tools/configure.py`. Na raiz, rode `python3 tools/configure.py` e revise a diferença no HTML. Mantenha os atributos de configuração na mesma ordem. O script usa a biblioteca padrão do Python e pode ser executado de novo sem gerar outras mudanças.
- Selecione `heritage-royal` ou `signature-classic` em `BRAND`. O primeiro tem fundo preto e usa composição de luz sobre o fundo escuro. O segundo tem transparência. As duas versões otimizadas estão em `assets/images/branding/`. Os originais permanecem em `assets/images/editorial/`.
- O tema fica em `assets/css/royal.css`. Estrutura e responsividade ficam em `site.css`. A animação usa `motion.css` e `assets/js/motion.js`. O comportamento de menu, galeria e troca manual das fotos fica em `assets/js/site.js`. Os pesos latinos de Playfair Display e Montserrat são locais, com as licenças OFL em `assets/fonts/`.
- A marca surge em 1,8 s. Os pontos de luz usam CSS uma única vez e saem do DOM em até 3,89 s após o início do script. Há 16 pontos até 940 px e 32 nas telas maiores. O site preserva a rolagem nativa, respeita a redução de movimento e não mantém um ciclo JavaScript por quadro.
- Os eventos locais `whatsapp_click`, `service_interest`, `convenience_interest`, `directions_click` e `review_click` indicam intenção. Nenhum deles confirma reserva, compra ou entrega da mensagem. Não há transmissão a plataformas de terceiros.

### Antes de publicar

1. Obter autorização para exibição pública dos ativos pessoais e a escolha final da marca. O repositório é público. A diretiva `noindex` não restringe acesso. Manter as legendas das imagens conceituais até substituí-las por fotografias autorizadas.
2. Validar serviços, apresentação profissional, conveniência e canal comercial com Henderson. Confirmar endereço e horários antes de exibi-los. Manter desativados tempo de carreira, avaliações, estrelas e números sem comprovação.
3. Homologar o Perfil da Empresa, a rota e as avaliações. Preencher os campos de `GOOGLE` apenas com destinos aprovados. Conferir o destino do QR antes de informar o caminho da imagem. Validar cada link e a leitura física do código.
4. Conferir o layout e o WhatsApp em Android e iOS reais. Revisar acessibilidade com leitor de tela. Repetir Lighthouse e verificar os links sob o caminho definitivo. Medir INP em campo apenas após autorização para o método de medição. Meta de até 200 ms no percentil 75.
5. Aguardar aprovação expressa para merge e publicação. Só então definir a URL canônica, preencher dados estruturados locais com fatos verificados e revisar a diretiva de indexação.
