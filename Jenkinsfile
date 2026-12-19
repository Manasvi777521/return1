pipeline{
  agent any
  stages{
    stage('checkout code'){
      steps{
        checkout scm
      }
    }
    stage('build"){
        steps{
          echo "verification python application"
          bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m py_compile app.py'
        }
    }
    stage('test'){
      steps{
        echo "Excuting automated tests"
        bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m unittest app'
      }
    }
    stage('run'){
      steps{
        bat '"C:\\Users\\manasvi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" app.py'
      }
    }
  }
  post{
    success{
      echo 'CI pipeline success'
    }
    failure{
      echo 'CI pipeline failed'
    }
  }
}
          
          
