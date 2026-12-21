// ไปป์ไลน์ CI ของแอปลิงก์สั้น (declarative pipeline) — โครงตั้งต้นของ lab บทที่ 5
// ไฟล์นี้ผ่าน declarative linter แล้ว รันได้ทันที แต่แต่ละ stage ยังแค่พิมพ์ข้อความ
// เติมงานตามคอมเมนต์ที่มีหมายเลขทีละข้อ แล้ว commit + สั่ง build ดูผลใน Jenkins ทุกครั้ง
pipeline {
    agent any

    options {
        skipDefaultCheckout()  // ดึงโค้ดเองใน stage Checkout
        timeout(time: 15, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10', artifactNumToKeepStr: '5'))
        disableConcurrentBuilds()
    }
    triggers { 
        pollSCM('H/5 * * * *') 
    }

    environment {
        IMAGE_NAME = 'shortener'
    }

    stages {
        stage('Checkout') {
            steps {
                script {
                    def scmVars = checkout scm
                    // TODO 3: เก็บรหัส commit แบบสั้น 7 ตัวไว้ใน env.GIT_SHORT
                    //         แล้วตั้ง env.IMAGE_TAG = "<เลข build>-<รหัส commit สั้น>"
                    env.GIT_SHORT = scmVars.GIT_COMMIT.substring(0, 7)
                    env.IMAGE_TAG = "${env.BUILD_NUMBER}-${env.GIT_SHORT}"
                    
                    env.GIT_SHORT = scmVars.GIT_COMMIT[0..6]
                    env.IMAGE_TAG = "${BUILD_NUMBER}-${env.GIT_SHORT}"
                    echo "ดึงโค้ด commit ${scmVars.GIT_COMMIT} แล้ว"
                }
            }
        }

        stage('Lint') {
            // TODO 4: รัน stage นี้ใน container python:3.12-slim (agent docker + reuseNode true)
            steps {
                // TODO 5: สร้าง venv ชื่อ .venv ติดตั้ง requirements-dev.txt แล้วรัน ruff check และ ruff format --check
                echo 'TODO: lint ด้วย ruff'
            }
        }

        stage('Test') {
            // TODO 6: ใช้ agent แบบเดียวกับ stage Lint
            steps {
                // TODO 7: รัน pytest ให้เขียนผลเป็น JUnit XML ที่ reports/junit.xml และ coverage ที่ reports/coverage.xml
                echo 'TODO: test ด้วย pytest'
            }
            // TODO 8: เพิ่ม post { always { ... } } เรียก junit กับ reports/junit.xml
            //         และ archiveArtifacts ไฟล์ reports/coverage.xml
        }

        stage('Build Image') {
            steps {
                // TODO 9: docker build แล้วติด tag ${IMAGE_NAME}:${IMAGE_TAG}
                echo 'TODO: build image'
            }
        }
    }

    post {
        always {
            echo "จบ build #${BUILD_NUMBER}"
        }
        // TODO 10: เพิ่ม success และ failure ให้พิมพ์ข้อความแจ้งผลที่บอกได้ว่าได้ image อะไร หรือต้องไปดูตรงไหน
    }
}
