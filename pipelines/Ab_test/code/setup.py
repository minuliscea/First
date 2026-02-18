from setuptools import setup, find_packages
setup(
    name = 'Ab_test',
    version = '1.0',
    packages = find_packages(include = ('ab_test*', )) + ['prophecy_config_instances.ab_test'],
    package_dir = {'prophecy_config_instances.ab_test' : 'configs/resources/ab_test'},
    package_data = {'prophecy_config_instances.ab_test' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.10'],
    entry_points = {
'console_scripts' : [
'main = ab_test.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
