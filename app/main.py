import pyautogui as pag
import pandas as pd


def message_box(title, message):
    return pag.alert(text=message, title=title) # type: ignore

def coloca_tela_primeiro_plano():
    # Função para colocar a tela do Renave em primeiro plano
    pag.hotkey('winleft', 'd')  # Abre desktop.
    #Alterna entre telas
    pag.keyDown('alt')
    pag.press('tab')
    pag.press('tab')
    pag.keyUp('alt')

if __name__ == "__main__":
    # message_box("RPA NBS Renave Entregas VD", "Atenção!! O processo automático de geração de entrega do Renave irá iniciar. " \
    # "\n\n  Antes de clicar em OK para iniciar o processo."
    # "\n\n  Garanta que o Ger_Veic esteja aberto na tela do Renave Zero KM. " \
    # )    


    file_path_chassi = "app/files/chassi.csv"
    df_chassi = pd.read_csv(file_path_chassi, sep=";")

    for index, row in df_chassi.iterrows():
        chassi = row['chassi']
        print(f"Processando chassi: {chassi}")
        # Aqui você pode adicionar o código para interagir com o Renave usando o chassi

    coloca_tela_primeiro_plano()