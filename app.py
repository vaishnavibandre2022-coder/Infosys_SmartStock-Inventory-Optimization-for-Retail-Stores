from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

@app.after_request
def after_request(response):
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

# Load the model and encoders (using dummy model for now)
def load_pickle(path):
    try:
        with open(path, 'rb') as file:
            return pickle.load(file)
    except:
        return None

# Define dropdown options for Store-based prediction
Store_Ids_Var = ['str001', 'str002', 'str003', 'str004', 'str005', 'str006', 'str007', 'str008', 'str009', 'str010']
Store_Types_Var = ['S1', 'S2', 'S3', 'S4']
Location_Types_Var = ['L1', 'L2', 'L3', 'L4', 'L5']
Region_Codes_Var = ['R1', 'R2', 'R3', 'R4']
Holidays_Var = ['0', '1']
Discounts_Var = ['0', '1']
Dates_Var = ['2018-01-01', '2018-01-02', '2018-01-03', '2018-01-04', '2018-01-05']

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            # Get form data matching HTML field names
            Store_Id_Get = request.form.get('Store_Id')
            Store_Type_Get = request.form.get('Store_Type')
            Location_Type_Get = request.form.get('Location_Type')
            Region_Code_Get = request.form.get('Region_Code')
            Holiday_Get = request.form.get('Holiday')
            Discount_Get = request.form.get('Discount_Offered')
            Date_Get = request.form.get('Date')

            # Simple prediction logic (replace with actual model)
            base_sales = 5000
            if Store_Type_Get == 'S4':
                base_sales *= 1.5
            if Location_Type_Get == 'L1':
                base_sales *= 1.2
            if Holiday_Get == '1':
                base_sales *= 1.3
            if Discount_Get == '1':
                base_sales *= 1.4

            prediction = base_sales + (hash(Store_Id_Get) % 1000)
            
            return render_template('result.html', sales=prediction)

        except Exception as e:
            print(f"Error: {str(e)}")
            return "An error occurred while processing your request."

    return render_template('index.html',
                           Store_Ids=Store_Ids_Var,
                           Store_Types=Store_Types_Var,
                           Location_Types=Location_Types_Var,
                           Region_Codes=Region_Codes_Var,
                           Holidays=Holidays_Var,
                           Discounts=Discounts_Var,
                           Dates=Dates_Var)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)