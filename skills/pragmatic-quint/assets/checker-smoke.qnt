module checker_smoke {
  var phase: int

  action init = phase' = 0
  action step = phase' = if (phase == 0) 1 else phase

  val staysAtZero = phase == 0
  val phaseIsKnown = Set(0, 1).contains(phase)

  run reachesOneTest = init.then(step).expect(phase == 1)
}
