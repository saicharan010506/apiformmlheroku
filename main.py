# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:27:58 2026

@author: HP
"""

# -*- coding: utf-8 -*-
"""
Created on Wed Jul  1 15:36:53 2026

@author: HP
"""
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import json
import uvicorn
from pyngrok import ngrok
from fastapi.middleware.cors import CORSMiddleware
import nest_asyncio

app=FastAPI()
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class model_input(BaseModel):
    radius_mean: float
    texture_mean: float
    perimeter_mean: float
    area_mean: float
    smoothness_mean: float
    compactness_mean: float
    concavity_mean: float
    concave_points_mean: float
    symmetry_mean: float
    fractal_dimension_mean: float

    radius_se: float
    texture_se: float
    perimeter_se: float
    area_se: float
    smoothness_se: float
    compactness_se: float
    concavity_se: float
    concave_points_se: float
    symmetry_se: float
    fractal_dimension_se: float

    radius_worst: float
    texture_worst: float
    perimeter_worst: float
    area_worst: float
    smoothness_worst: float
    compactness_worst: float
    concavity_worst: float
    concave_points_worst: float
    symmetry_worst: float
    fractal_dimension_worst: float

#loading the saved model
breast_cancer_model=pickle.load(open('breast_cancer.sav','rb'))

@app.post('/breast_cancer_prediction')
def breast_cancerpred(input_parameters: model_input):

    input_data = input_parameters.json()
    input_dictionary = json.loads(input_data)

    input_list = [
        input_dictionary['radius_mean'],
        input_dictionary['texture_mean'],
        input_dictionary['perimeter_mean'],
        input_dictionary['area_mean'],
        input_dictionary['smoothness_mean'],
        input_dictionary['compactness_mean'],
        input_dictionary['concavity_mean'],
        input_dictionary['concave_points_mean'],
        input_dictionary['symmetry_mean'],
        input_dictionary['fractal_dimension_mean'],
        input_dictionary['radius_se'],
        input_dictionary['texture_se'],
        input_dictionary['perimeter_se'],
        input_dictionary['area_se'],
        input_dictionary['smoothness_se'],
        input_dictionary['compactness_se'],
        input_dictionary['concavity_se'],
        input_dictionary['concave_points_se'],
        input_dictionary['symmetry_se'],
        input_dictionary['fractal_dimension_se'],
        input_dictionary['radius_worst'],
        input_dictionary['texture_worst'],
        input_dictionary['perimeter_worst'],
        input_dictionary['area_worst'],
        input_dictionary['smoothness_worst'],
        input_dictionary['compactness_worst'],
        input_dictionary['concavity_worst'],
        input_dictionary['concave_points_worst'],
        input_dictionary['symmetry_worst'],
        input_dictionary['fractal_dimension_worst']
    ]

    prediction = breast_cancer_model.predict([input_list])

    if prediction[0] == 0:
        return {'Breast Cancer Prediction': 'The tumor is Malignant'}
    else:
        return {'Breast Cancer Prediction': 'The tumor is Benign'}

    