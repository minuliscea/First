from setuptools import setup, find_packages
setup(
    name = 'PricingSummary',
    version = '1.0',
    packages = find_packages(include = ('pricingsummary*', )) + ['prophecy_config_instances.pricingsummary'],
    package_dir = {'prophecy_config_instances.pricingsummary' : 'configs/resources/pricingsummary'},
    package_data = {'prophecy_config_instances.pricingsummary' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.10'],
    entry_points = {
'console_scripts' : [
'main = pricingsummary.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
