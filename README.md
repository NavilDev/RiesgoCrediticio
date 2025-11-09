💼 Proyecto: RiesgoCrediticio — Sistema de análisis de riesgo crediticio con IA

📘 Descripción:
Aplicación web desarrollada con Flask y TensorFlow que analiza el riesgo crediticio de un cliente bancario a partir de sus datos financieros y personales.
El sistema genera un dataset sintético con perfiles de clientes mediante Faker, preprocesa los datos, entrena una red neuronal para clasificar el riesgo y ofrece una interfaz web interactiva donde el usuario puede ingresar los datos de un nuevo cliente y obtener la predicción en tiempo real.

⚙️ Funcionalidades principales:
	•	Generación automática de datos de clientes con Faker.
	•	Preprocesamiento y escalado de variables con Pandas y Scikit-learn.
	•	Entrenamiento de una red neuronal densa con TensorFlow / Keras.
	•	Almacenamiento y carga de modelos con Joblib y H5.
	•	API REST con Flask para predicción en tiempo real.
	•	Interfaz web dinámica con HTML, CSS y JavaScript (gráfico circular del riesgo con Chart.js).

🧠 Modelo de IA:
	•	Red neuronal multicapa (MLP) entrenada para clasificar clientes según su probabilidad de impago.
	•	Métrica principal: accuracy sobre datos de test.

🛠️ Tecnologías utilizadas:
	•	Backend: Python, Flask
	•	Machine Learning: TensorFlow / Keras, Scikit-learn, Pandas, NumPy
	•	Frontend: HTML5, CSS3, JavaScript, Chart.js
	•	Data Generation: Faker
	•	Serialización: Joblib, HDF5
	•	Control de versiones: Git y GitHub

🚀 Objetivo:
Automatizar la evaluación del riesgo crediticio de clientes mediante técnicas de aprendizaje automático, ofreciendo a entidades financieras una herramienta sencilla y visual para tomar decisiones basadas en datos.
