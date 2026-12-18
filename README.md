# salao-henderson-reis
Salão Henderson Reis | Website institucional premium, autoridade profissional, tradição em Valinhos e agendamento via WhatsApp. Engenharia e desenvolvimento OLEGARIO TECH.

## OT Beauty Pro V0.1.1 · Royal Signature

Demonstração para revisão comercial. O HTML estático funciona direto do disco. Para simular o endereço do GitHub Pages, rode `python3 -m http.server 8811 --bind 127.0.0.1` na pasta imediatamente acima do repositório e abra [a prévia local](http://127.0.0.1:8811/salao-henderson-reis/). Não há dependências de execução, coleta de dados, formulários ou mapa incorporado.

### Edição

- Edite o conteúdo e os componentes em `index.html`. Os caminhos são relativos. O HTML entregue já contém os links de contato e funciona sem JavaScript.
- Altere o número, as mensagens, a marca ou os destinos do Google em `tools/configure.py`. Na raiz, rode `python3 tools/configure.py` e revise a diferença no HTML. Mantenha os atributos de configuração na mesma ordem. O script usa a biblioteca padrão do Python e pode ser executado de novo sem gerar outras mudanças.
- Selecione `heritage-royal` ou `signature-classic` em `BRAND`. O primeiro tem fundo preto e usa composição de luz sobre o fundo escuro. O segundo tem transparência. As duas versões otimizadas estão em `assets/images/branding/`. Os originais permanecem em `assets/images/editorial/`.
- O tema fica em `assets/css/royal.css`. Estrutura e responsividade ficam em `site.css`. A animação usa `motion.css` e `assets/js/motion.js`. O comportamento de menu, galeria e troca manual das fotos fica em `assets/js/site.js`. Os pesos latinos de Playfair Display e Montserrat são locais, com as licenças OFL em `assets/fonts/`.
- A marca surge em 1,8 s. Os pontos de luz usam CSS uma única vez e saem do DOM em até 3,89 s após o início do script. Há 16 pontos até 940 px e 32 nas telas maiores. O site preserva a rolagem nativa, respeita a redução de movimento e não mantém um ciclo JavaScript por quadro.
- Os eventos locais `whatsapp_click`, `service_interest`, `convenience_interest`, `directions_click` e `review_click` indicam intenção. Nenhum deles confirma reserva, compra ou entrega da mensagem. Não há transmissão a plataformas de terceiros.

### Demonstração comercial

A demonstração usa GitHub Pages em `main` e `/(root)`. O marcador de versão está em `data-release`. Manter `noindex` nesta etapa e as legendas das imagens conceituais. A diretiva de indexação não restringe o acesso público.

- Perfil do Google, rota, avaliações e formulário verificados em 18/12/2026. A nota e a contagem são uma fotografia da data indicada. Na revisão dos dados, atualizar também a data de consulta, o horário e o endereço. Não substituir o WhatsApp comercial pelo telefone do Maps sem confirmação.
- O QR local aponta para o formulário de avaliação. Se o destino mudar, gerar o PNG novamente, conferir a leitura e revisar o endereço em `GOOGLE`.
- Deixar `YEARS = None` até confirmação. O contador é opcional e mostra o valor confirmado sem animação quando há preferência por movimento reduzido ou JavaScript desativado.
- A opção de marca permanece em avaliação. Confirmar os serviços antes de promovê-los individualmente. A mini conveniência está em implantação.
- Revisar em celulares reais e com leitor de tela. Medir INP em campo apenas após aprovação da mensuração. Meta de até 200 ms no percentil 75.
