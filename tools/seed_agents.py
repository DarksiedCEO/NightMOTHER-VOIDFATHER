from core.orchestration.scaffold import scaffold
if __name__ == '__main__':
    scaffold('agents/nightmother', ['leak_detector','persona_keeper'])
    scaffold('agents/voidfather', ['resource_throttler','backpressure_regulator'])
    print('seeded')
