# Organização do projeto:

.streamlit - config.toml
é o arquivo de configuração da aplicação, la você define os temas, fonte, cores e algumas configurações como do que exibir pro usuario quando aparecer algum erro 

Pages
ficam os arquivos python das paginas, o streamlit reconhece sozinho as outras paginas e ja joga na barra lateral, você nomeia com "Número da pagina"_"Nome que você quer que exiba".py então fica 2_Aplicação.py por exemplo

.gitignore são os arquivos que devem ser ignorados quando enviar para o github, como por exemplo a pasta de ambiente virtual

readme.txt onde faz a explicação e documentação

requirements ficam as bibliotecas necessarias

utils.py ficam funções globais uteis que eu posso chamar em qualquer pagina
