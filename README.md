# salao-henderson-reis
Salão Henderson Reis | Website institucional premium, autoridade profissional, tradição em Valinhos e agendamento via WhatsApp. Engenharia e desenvolvimento OLEGARIO TECH.

## OT Beauty Pro V0.2 · Royal Legacy & Empório Experience

Demonstração para revisão comercial. A página principal continua dedicada ao salão. Para testar as rotas relativas como no GitHub Pages, rode `python3 -m http.server 8811 --bind 127.0.0.1` na pasta imediatamente acima do repositório e abra [a prévia local](http://127.0.0.1:8811/salao-henderson-reis/). Não há dependências de execução, coleta de dados, formulários ou mapa incorporado.

### Edição

- Edite o salão em `index.html` e a segunda experiência em [emporio/index.html](emporio/index.html). Os caminhos são relativos. O HTML entregue já contém os links de contato e funciona sem JavaScript.
- Altere o número, as mensagens, a marca ou os destinos do Google em `tools/configure.py`. Na raiz, rode `python3 tools/configure.py` e revise a diferença no HTML. Mantenha os atributos de configuração na mesma ordem. O script usa a biblioteca padrão do Python e pode ser executado de novo sem gerar outras mudanças.
- Selecione `heritage-royal` ou `signature-classic` em `BRAND`. O primeiro tem fundo preto e usa composição de luz sobre o fundo escuro. O segundo tem transparência. As duas versões otimizadas estão em `assets/images/branding/`. Os originais permanecem em `assets/images/editorial/`.
- O tema fica em `assets/css/royal.css`. Estrutura e responsividade ficam em `site.css`. A animação usa `motion.css` e `assets/js/motion.js`. O comportamento de menu, galeria e troca manual das fotos fica em `assets/js/site.js`. Os pesos latinos de Playfair Display e Montserrat são locais, com as licenças OFL em `assets/fonts/`.
- A marca surge em 1,8 s. Os pontos de luz usam CSS uma única vez e saem do DOM em até 3,89 s após o início do script. Há 16 pontos até 940 px e 32 nas telas maiores. O site preserva a rolagem nativa, respeita a redução de movimento e não mantém um ciclo JavaScript por quadro.
- Os eventos locais `whatsapp_click`, `service_interest`, `convenience_interest`, `directions_click` e `review_click` indicam intenção. Nenhum deles confirma reserva, compra ou entrega da mensagem. Não há transmissão a plataformas de terceiros.

### Demonstração comercial

A V0.2 fica em PR draft até homologação e nova autorização da direção. O site publicado usa GitHub Pages em `main` e `/(root)`. O marcador de versão está em `data-release`. Manter `noindex` nesta etapa e as legendas das imagens conceituais. A diretiva de indexação não restringe o acesso público.

- Perfil do Google, rota, avaliações e formulário verificados em 18/12/2026. A nota e a contagem são uma fotografia da data indicada. Na revisão dos dados, atualizar também a data de consulta, o horário e o endereço. Não substituir o WhatsApp comercial pelo telefone do Maps sem confirmação.
- O QR local aponta para o formulário de avaliação. Se o destino mudar, gerar o PNG novamente, conferir a leitura e revisar o endereço em `GOOGLE`.
- Revisar em celulares reais e com leitor de tela. Medir INP em campo apenas após aprovação da mensuração.

### Trajetória e fontes

A [publicação original](https://www.instagram.com/p/DQ4zJ80kU7v/) de [Os Melhores do Ano](https://www.instagram.com/osmelhoresdoanopatenteado/) de 10/11/2025 identifica Henderson como representante de Valinhos e menciona 28 anos de atuação. A cerimônia foi anunciada para 24/11/2025 em Campinas. O texto não confirma o resultado ou a categoria.

- `YEARS` é o número histórico atribuído à publicação. Não incrementar anualmente. Use `None` para ocultar o contador. Sem JavaScript ou com movimento reduzido o valor fica estático.
- `START_YEAR` guarda a referência de 1998. `START_REFERENCE=True` permite exibir a referência fornecida na identidade histórica. `START_CONFIRMED` continua desativado até confirmação direta da data de início da carreira. Ao confirmar, revise a atribuição do dado histórico, o selo e a linha do tempo.
- Em `DOCUMENT`, só use a foto documental autorizada, com caminho local, dimensões, descrição fiel e crédito. Ela substituirá o ornamento. O registro documental `henderson-reis-registro-trofeu.webp` é um recorte da fotografia fornecida à OT, com compressão WebP e sem recriação do troféu. A categoria, data e resultado ainda precisam de confirmação; não atribuir automaticamente o troféu à edição de 2025. Mantenha `PRESS` vazio até validar identidade, fontes e autorização.

### OT Dual Business Experience

O [Empório](http://127.0.0.1:8811/salao-henderson-reis/emporio/) usa o mesmo menu, carrossel, galeria, sistema de movimento e canal de WhatsApp. A página tem a própria paleta e abertura em `assets/css/emporio.css`. A barra móvel consulta produtos. No salão ela agenda horários. Os dois perfis do Instagram ficam no rodapé, sem integração de feed.

- Centralize o nome provisório em `EMPORIO` e os produtos em `PRODUCTS`. A ordem dos itens determina a ordem dos slides secundários identificados em `SLIDES`. Edite as mensagens em `MESSAGES` e `PRODUCT_MESSAGE`. Gere novamente as duas páginas após mudanças. Mantenha os marcadores HTML nas áreas geradas.
- `SAME_ADDRESS` controla a rota para o endereço do salão. Habilitado na demonstração com base no relato presencial da direção, que informa que o Empório fica no mesmo espaço do salão. Confirmar a localização e os horários com o cliente antes da homologação comercial. Não reutilize a nota e o QR do salão para produtos.
- Os dez WebP de 1000 × 1000 em `assets/images/emporio/` são recriações por IA. O rótulo real prevalece. Para atualizar a vitrine, preserve os originais e exporte em `assets/images/web/emporio/` as miniaturas de 416 × 416 sem o prefixo `emporio-` e a abertura de 744 × 744. Atualize também os textos alternativos. A galeria abre os originais sob demanda. Com JavaScript desligado o navegador pode carregar de imediato imagens com `loading="lazy"`.
- Valide as seis opções de filtro, a ampliação dentro da categoria e o retorno ao salão em ambas as larguras. Os links de WhatsApp abrem um texto editável. Teste seus parâmetros sem enviar mensagens.

### Retomada Hipásia

Refinamentos documentais e de navegação em branch de desenvolvimento, sem merge. Verificações estáticas de caminhos e WhatsApp, ausência de indexação e consistência de dados. Lighthouse e homologação em navegadores/dispositivos continuam necessários antes da publicação. A aprovação definitiva da identidade, premiação e os horários do Empório permanecem pendentes.

### V0.2.1 — Visual Cleanup & OT Footer

Remoção das numerações e selos sobre os cards de serviços, com informação de origem das imagens preservada em notas de seção. O catálogo mantém as categorias, sem adicionar numeração. Rodapé de ambas as páginas usa o monograma WebP institucional original de `ot-sales-pro-rodrigo-zani`, com assinatura Engenharia digital por Olegario Tech. Sem mudanças nas jornadas comerciais.
