from setuptools import setup, find_packages

setup(
    name='graph_mining_pipeline',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=['networkx>=3.2', 'numpy>=1.24', 'scipy>=1.10', 'pandas>=2.0', 'scikit-learn>=1.3', 'requests>=2.31'],
    extras_require={'learn': ['matplotlib>=3.7', 'jupyterlab>=4', 'nbformat>=5', 'pytest>=8'], 'deep': ['torch>=2.2'], 'visual': ['plotly>=5', 'streamlit>=1.30'], 'embeddings': ['node2vec', 'python-louvain']},
    python_requires='>=3.10',
    entry_points={'console_scripts': ['xvarna-graph=graphlab.__main__:main']},
)
