student_data = {
    
    'id1' :
                
    {'name':['Hashir'],
    'class':['08th'],
    'subject_integeration':['Physics','Chemistery','Biology']
    },

    'id2' :

    {'name':['Abuzar'],
    'class':['08th'],
    'subject_integeration':['Physics','Chemistery','Biology']
    },

    'id3' :

    {'name':['Aaban'],
    'class':['08th'],
    'subject_integeration':['Physics','Chemistery','Biology']
    },

    'id4' :

    {'name':['Minahil'],
    'class':['08th'],
    'subject_integeration':['Physics','Chemistery','Biology']
    },
}

result = {}

for key, value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)