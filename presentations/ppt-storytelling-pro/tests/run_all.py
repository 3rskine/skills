from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
for name in ('test_photo.py','test_outcomes.py','test_plan.py','test_artifact.py','test_coast.py','test_briefing.py','test_public_assets.py','test_language_pairs.py','test_release_package.py','test_evolution.py'):
    subprocess.run([sys.executable,str(root/name)],check=True)
print('All v5 suites completed. No desktop playback or human validation implied.')
