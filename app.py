from flask import Flask,render_template,request
import pickle
app = Flask(__name__)
model = pickle.load(open('model.pkl','rb'))
@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        v1=int(request.form['inp1'])
        v2=int(request.form['inp2'])
        v3=int(request.form['inp3'])
        v4=int(request.form['inp4'])
        v5=float(request.form['inp5'])
        v6=int(request.form['inp6'])
        v7=int(request.form['inp7'])
        v8=int(request.form['inp8'])

        inp9=request.form['inp9']
        if inp9=='no':
            v9=0
        else:
            v9=1

        inp10=request.form['inp10']
        if inp10=='no':
            v10=0
        else:
            v10=1

        # 'occasional', 'regular', 'no'
        inp11=request.form['inp11']
        if inp11=='no':
            v11=0
        elif inp11=='occasional':
            v11=1
        else:
            v11=2

        inp12=request.form['inp12']

        if inp12=='high':
            v12=0
        elif inp12=='low':
            v12=1
        else:
            v12=2

        pred_y=model.predict([[v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12]])

        if pred_y[0]==0:
            dis='Diabetes'
        elif pred_y[0]==1:
            dis='Healthy'
        else:
            dis='HeartDisease'

        return render_template('result.html',pred=dis)

# app.run(debug=True)

