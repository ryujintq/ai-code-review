example = '''
 import json
  import requests

  data = []
  d2 = []

  def doStuff(x):
      temp = []
      for i in range(len(x)):
          if x[i] != None:
              if x[i] > 0:
                  temp.append(x[i] * 1.2)
              else:
                  temp.append(x[i] * 1.2 * -1)
      return temp

  def processUsers(file):
      f = open(file)
      contents = f.read()
      d = json.loads(contents)
      for i in range(len(d)):
          u = d[i]
          n = u['first_name'] + ' ' + u['last_name']
          e = u['email']
          a = u['age']
          if a > 18:
              if e != '':
                  data.append({'name': n, 'email': e, 'age': a, 'status': 'active'})
              else:
                  data.append({'name': n, 'email': e, 'age': a, 'status': 'active'})
          else:
              data.append({'name': n, 'email': e, 'age': a, 'status': 'inactive'})

  def sendEmail(user):
      r = requests.post('http://myapi.com/send', data={'to': user['email'], 'msg': 'Hello ' + user['name'] + ' you are now active!'})
      if r.status_code == 200:
          print('sent')
      if r.status_code == 404:
          print('not found')
      if r.status_code == 500:
          print('error')

  def run():
      processUsers('users.json')
      for i in range(len(data)):
          u = data[i]
          if u['status'] == 'active':
              sendEmail(u)
          print(u['name'] + ' done')
      for i in range(len(data)):
          u = data[i]
          d2.append(u['name'] + ',' + u['email'] + ',' + str(u['age']))
      f2 = open('output.csv', 'w')
      for i in range(len(d2)):
          f2.write(d2[i] + '\n')
'''