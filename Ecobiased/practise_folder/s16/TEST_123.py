json1 = {"user": {"name": "Ashish", "age": 30}}
json2 = {"user": {"name": "Ashish", "age": 31, "email": "ashish@test.com"}}

{
  "modified": {"user.age": (30, 31)},
  "added": {"user.email": "ashish@test.com"},
  "removed": {}
}


def generate_report(json1, json2):
    result_dict = {}
    for key, value in json1.items():
        if key not in json2.keys():
            result_dict['removed'] = [value]
        for key1, value1 in value.items():
            if key1 not in json2[key]:
                result_dict['removed'].append(value1)
            elif key1 in json2[key] and json1[key][key1] != json2[key][key1]:
                if 'modified' in result_dict and result_dict['modified']:
                    result_dict['modified'].append(value1)
                else:
                    result_dict['modified'] = [value1]
    return result_dict


print(generate_report(json1, json2))








