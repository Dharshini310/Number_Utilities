pipeline{
    agent any 

    stages {
        stage("Pytest Installation")
        {
            steps {
                bat "python -m pip install pytest"
            }
        }

        stage("Run Tests") 
        {
            steps {
                bat "python -m pytest"
            }
        }
    }
}