
"""
This file is part of the Lambda Layer.
It gets deployed separately and can be reused
across multiple Lambda functions.

to zip it : zip -r utils_layer.zip python/

Command	Meaning
zip	              Creates a ZIP archive
-r	              Includes folders and their contents recursively
utils_layer.zip	  Output archive name
python/	Folder    containing Layer code


structure of the zip file:
utils_layer.zip
│
└── python/        --> Mandatory folder name for Lambda Layer, if we want to be support for python relaated runtime environments and place python files in it.
    └── utils.py

    
-Example 1: Test event for the Lambda function:

{
  "conversion_type": "celsius_to_fahrenheit",
  "value": 37
}

-Example 2: Test event for the Lambda function:

{
  "value": 42,
  "conversion": "km_to_miles"
}    
"""

def celsius_to_fahrenheit(c):
    return round((c * 9 / 5) + 32, 2)


def fahrenheit_to_celsius(f):
    return round((f - 32) * 5 / 9, 2)


def km_to_miles(km):
    return round(km * 0.621371, 2)


def kg_to_pounds(kg):
    return round(kg * 2.20462, 2)
