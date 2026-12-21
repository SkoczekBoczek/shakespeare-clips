; Reguły produkcji
(defrule recommend-henry-viii
   (desired-activity take-nap)
   (not (desired-activity ~take-nap))
   =>
   (assert (ui-state
      (type conclusion)
      (id henry-viii))))

(defrule recommend-cymbeline-explicit
   (desired-activity all-of-the-above)
   =>
   (assert (ui-state
      (type conclusion)
      (id cymbeline))))

(defrule recommend-cymbeline-multiple-moods
   (not (desired-activity all-of-the-above))
   (exists (and (desired-activity ?first)
                (desired-activity ?second&~?first)))
   =>
   (assert (ui-state
      (type conclusion)
      (id cymbeline))))

(defrule recommend-pericles
   (desired-activity shipwrecks-and-pirates)
   (not (desired-activity ~shipwrecks-and-pirates))
   =>
   (assert (ui-state
      (type conclusion)
      (id pericles))))

(defrule recommend-two-noble-kinsmen
   (desired-activity more-chaucer)
   (not (desired-activity ~more-chaucer))
   =>
   (assert (ui-state
      (type conclusion)
      (id two-noble-kinsmen))))

(defrule recommend-titus-andronicus-from-laugh
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction hilarious)
   =>
   (assert (ui-state
      (type conclusion)
      (id titus-andronicus))))

(defrule recommend-twelfth-night
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing twins-awesome)
   =>
   (assert (ui-state
      (type conclusion)
      (id twelfth-night))))

(defrule recommend-as-you-like-it
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing no-twins)
   (forest-setting love-forests)
   (forest-inhabitants shepherds)
   =>
   (assert (ui-state
      (type conclusion)
      (id as-you-like-it))))

(defrule recommend-two-gentlemen-of-verona
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing no-twins)
   (forest-setting love-forests)
   (forest-inhabitants bandits)
   =>
   (assert (ui-state
      (type conclusion)
      (id two-gentlemen-of-verona))))

(defrule recommend-merchant-of-venice
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing no-twins)
   (forest-setting prefer-city)
   =>
   (assert (ui-state
      (type conclusion)
      (id merchant-of-venice))))

(defrule recommend-comedy-of-errors
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing sounds-like-fun)
   =>
   (assert (ui-state
      (type conclusion)
      (id comedy-of-errors))))

(defrule recommend-tempest
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest love-magic)
   (magic-type illusion)
   =>
   (assert (ui-state
      (type conclusion)
      (id tempest))))

(defrule recommend-midsummer-nights-dream
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest love-magic)
   (magic-type fairies)
   =>
   (assert (ui-state
      (type conclusion)
      (id midsummer-nights-dream))))

(defrule recommend-winters-tale
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest love-magic)
   (magic-type miracles)
   =>
   (assert (ui-state
      (type conclusion)
      (id winters-tale))))

(defrule recommend-loves-labours-lost
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type over-educated)
   =>
   (assert (ui-state
      (type conclusion)
      (id loves-labours-lost))))

(defrule recommend-much-ado-about-nothing
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type quarrelsome)
   (violently-quarrelsome just-argumentative)
   =>
   (assert (ui-state
      (type conclusion)
      (id much-ado-about-nothing))))

(defrule recommend-taming-of-the-shrew
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type quarrelsome)
   (violently-quarrelsome bring-it-on)
   =>
   (assert (ui-state
      (type conclusion)
      (id taming-of-the-shrew))))

(defrule recommend-measure-for-measure
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type reluctant)
   (nun-involved maybe)
   =>
   (assert (ui-state
      (type conclusion)
      (id measure-for-measure))))

(defrule recommend-alls-well-that-ends-well
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type reluctant)
   (nun-involved thats-weird)
   =>
   (assert (ui-state
      (type conclusion)
      (id alls-well-that-ends-well))))

(defrule recommend-merry-wives-of-windsor
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type married)
   =>
   (assert (ui-state
      (type conclusion)
      (id merry-wives-of-windsor))))

(defrule recommend-titus-andronicus-from-cry
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-the-best)
   (death-toll high)
   =>
   (assert (ui-state
      (type conclusion)
      (id titus-andronicus))))

(defrule recommend-hamlet
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-the-best)
   (death-toll moderate)
   =>
   (assert (ui-state
      (type conclusion)
      (id hamlet))))

(defrule recommend-timon-of-athens
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-the-best)
   (death-toll very-low)
   =>
   (assert (ui-state
      (type conclusion)
      (id timon-of-athens))))

(defrule recommend-romeo-and-juliet
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important love)
   (love-type stupid-immature)
   =>
   (assert (ui-state
      (type conclusion)
      (id romeo-and-juliet))))

(defrule recommend-antony-and-cleopatra
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important love)
   (love-type stupid-mature)
   =>
   (assert (ui-state
      (type conclusion)
      (id antony-and-cleopatra))))

(defrule recommend-othello
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important love)
   (love-type jealous-obsession)
   =>
   (assert (ui-state
      (type conclusion)
      (id othello))))

(defrule recommend-coriolanus
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important family)
   (preferred-parent mum)
   =>
   (assert (ui-state
      (type conclusion)
      (id coriolanus))))

(defrule recommend-king-lear
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important family)
   (preferred-parent dad)
   =>
   (assert (ui-state
      (type conclusion)
      (id king-lear))))

(defrule recommend-julius-caesar
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important power)
   (work-best-with friends)
   =>
   (assert (ui-state
      (type conclusion)
      (id julius-caesar))))

(defrule recommend-macbeth
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important power)
   (work-best-with significant-other)
   =>
   (assert (ui-state
      (type conclusion)
      (id macbeth))))

(defrule recommend-richard-ii
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important power)
   (work-best-with everyone-hates-me)
   =>
   (assert (ui-state
      (type conclusion)
      (id richard-ii))))

(defrule recommend-troilus-and-cressida
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history prefer-classics)
   =>
   (assert (ui-state
      (type conclusion)
      (id troilus-and-cressida))))

(defrule recommend-king-john
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting wow-yes)
   =>
   (assert (ui-state
      (type conclusion)
      (id king-john))))

(defrule recommend-henry-v
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time few-hours)
   (character-alignment good-guys)
   =>
   (assert (ui-state
      (type conclusion)
      (id henry-v))))

(defrule recommend-richard-iii
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time few-hours)
   (character-alignment bad-boys)
   =>
   (assert (ui-state
      (type conclusion)
      (id richard-iii))))

(defrule recommend-henry-iv
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time all-week)
   (epic-preference coming-of-age)
   =>
   (assert (ui-state
      (type conclusion)
      (id henry-iv))))

(defrule recommend-henry-vi
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time all-week)
   (epic-preference lots-of-battles)
   =>
   (assert (ui-state
      (type conclusion)
      (id henry-vi))))
