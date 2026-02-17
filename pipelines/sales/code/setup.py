from setuptools import setup, find_packages
setup(
    name = 'sales',
    version = '1.0',
    packages = find_packages(include = ('sales*', )) + ['prophecy_config_instances.sales'],
    package_dir = {'prophecy_config_instances.sales' : 'configs/resources/sales'},
    package_data = {'prophecy_config_instances.sales' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.10'],
    entry_points = {
'console_scripts' : [
'main = sales.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
