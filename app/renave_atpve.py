import time
import requests
import base64
import pandas as pd


lista_entregues_path = "app/files/chassis_entregues.csv"
df_entregues = pd.read_csv(lista_entregues_path, dtype={"chassi": str})

for index, row in df_entregues.iterrows():
    chassi = row['chassi']
    print(f"Processing chassis: {chassi}")
    url = "https://renave.estaleiro.serpro.gov.br/renave-ws/api/pdf-atpv"
    params = {"chassi": chassi}

    response = requests.get(
        url,
        params=params,
        cert=("app/certs/certificado.pem", "app/certs/chave.pem"),
        verify=True  # ou apontar para o bundle de CAs
    )

    if response.status_code == 200:
        base64_string = response.json().get('pdfAtpvBase64')
        if base64_string:
            pdf_data = base64.b64decode(base64_string)
            output_filename = f"app/atpv_file/atpve_{chassi}.pdf"
            with open(output_filename, "wb") as pdf_file:
                pdf_file.write(pdf_data)
            print(f"PDF file '{output_filename}' has been created successfully from Base64 data.")
        else:
            print(f"No PDF data found for chassis: {chassi}")
    else:
        print(f"Failed to retrieve data for chassis: {chassi}, Status Code: {response.status_code}")
    
    time.sleep(0.5)  # Aguarda 0.5 segundos entre as requisições
