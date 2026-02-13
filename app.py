# coding: utf-8
import os
from datetime import datetime
from flask import Flask, render_template, request
from dotenv import load_dotenv

# Librerías de Huawei Cloud
from huaweicloudsdkcore.auth.credentials import GlobalCredentials
from huaweicloudsdkbssintl.v2.region.bssintl_region import BssintlRegion
from huaweicloudsdkcore.exceptions import exceptions
from huaweicloudsdkbssintl.v2 import *

# Cargar variables de entorno desde .env
load_dotenv()

app = Flask(__name__)

def get_huawei_data(mes_consulta):
    """Conecta a Huawei Cloud y obtiene los datos de facturación."""
    ak = os.environ.get("CLOUD_SDK_AK")
    sk = os.environ.get("CLOUD_SDK_SK")
    
    if not ak or not sk:
        return None, "Error: No se encontraron las credenciales en el archivo .env"

    try:
        # Inicializar cliente
        credentials = GlobalCredentials(ak, sk)
        client = BssintlClient.new_builder() \
            .with_credentials(credentials) \
            .with_region(BssintlRegion.value_of("ap-southeast-1")) \
            .build()

        # Crear solicitud
        req = ShowCustomerMonthlySumRequest()
        req.bill_cycle = mes_consulta
        
        # Ejecutar consulta
        response = client.show_customer_monthly_sum(req)
        
        # Procesar datos: Ordenar por costo (Mayor a menor)
        items_sorted = sorted(response.bill_sums, key=lambda x: x.consume_amount, reverse=True)
        
        # Extraer nombre de la cuenta (si existe data)
        nombre_cuenta = "Desconocido"
        if items_sorted:
            # Tomamos el nombre del primer registro disponible
            nombre_cuenta = items_sorted[0].account_name

        # Empaquetar datos para la web
        datos = {
            'items': items_sorted,
            'total': response.consume_amount,
            'currency': response.currency,
            'cycle': mes_consulta,
            'account_name': nombre_cuenta
        }
        return datos, None

    except exceptions.ClientRequestException as e:
        return None, f"Error API Huawei: {e.error_msg}"
    except Exception as e:
        return None, f"Error inesperado: {str(e)}"

@app.route('/')
def index():
    # 1. Obtener mes (del selector o el actual por defecto)
    mes_actual = datetime.now().strftime("%Y-%m")
    mes_consulta = request.args.get('mes', mes_actual)

    # 2. Consultar datos
    data, error = get_huawei_data(mes_consulta)

    # 3. Mostrar error si falla
    if error:
        return f"<h1 style='color:red; font-family:sans-serif;'>{error}</h1>"
    
    # 4. Renderizar HTML con los datos
    return render_template('index.html', **data)

if __name__ == '__main__':
    print("🚀 Servidor iniciado. Abre tu navegador en: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)