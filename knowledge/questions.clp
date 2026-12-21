; Reguły zawierające pytania
(defrule ask-desired-activity
   (not (desired-activity ?))
   =>
   (assert (ui-state
      (type question)
      (id desired-activity)
      (selection-mode multiple)
      (options take-nap laugh cry swords all-of-the-above
               shipwrecks-and-pirates more-chaucer))))

(defrule ask-murder-reaction
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (not (murder-reaction ?))
   =>
   (assert (ui-state
      (type question)
      (id murder-reaction)
      (selection-mode single)
      (options disturbing hilarious))))

(defrule ask-cross-dressing
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (not (cross-dressing ?))
   =>
   (assert (ui-state
      (type question)
      (id cross-dressing)
      (selection-mode single)
      (options yes no))))

(defrule ask-twins-with-cross-dressing
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (not (twins-with-cross-dressing ?))
   =>
   (assert (ui-state
      (type question)
      (id twins-with-cross-dressing)
      (selection-mode single)
      (options twins-awesome no-twins))))

(defrule ask-forest-setting
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing no-twins)
   (not (forest-setting ?))
   =>
   (assert (ui-state
      (type question)
      (id forest-setting)
      (selection-mode single)
      (options love-forests prefer-city))))

(defrule ask-forest-inhabitants
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing yes)
   (twins-with-cross-dressing no-twins)
   (forest-setting love-forests)
   (not (forest-inhabitants ?))
   =>
   (assert (ui-state
      (type question)
      (id forest-inhabitants)
      (selection-mode single)
      (options shepherds bandits))))

(defrule ask-twins-without-cross-dressing
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (not (twins-without-cross-dressing ?))
   =>
   (assert (ui-state
      (type question)
      (id twins-without-cross-dressing)
      (selection-mode single)
      (options sounds-like-fun how-contrived))))

(defrule ask-magic-interest
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (not (magic-interest ?))
   =>
   (assert (ui-state
      (type question)
      (id magic-interest)
      (selection-mode single)
      (options love-magic no-magic))))

(defrule ask-magic-type
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest love-magic)
   (not (magic-type ?))
   =>
   (assert (ui-state
      (type question)
      (id magic-type)
      (selection-mode single)
      (options illusion fairies miracles))))

(defrule ask-lovers-type
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (not (lovers-type ?))
   =>
   (assert (ui-state
      (type question)
      (id lovers-type)
      (selection-mode single)
      (options over-educated quarrelsome reluctant married))))

(defrule ask-violently-quarrelsome
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type quarrelsome)
   (not (violently-quarrelsome ?))
   =>
   (assert (ui-state
      (type question)
      (id violently-quarrelsome)
      (selection-mode single)
      (options just-argumentative bring-it-on))))

(defrule ask-nun-involved
   (desired-activity laugh)
   (not (desired-activity ~laugh))
   (murder-reaction disturbing)
   (cross-dressing no)
   (twins-without-cross-dressing how-contrived)
   (magic-interest no-magic)
   (lovers-type reluctant)
   (not (nun-involved ?))
   =>
   (assert (ui-state
      (type question)
      (id nun-involved)
      (selection-mode single)
      (options maybe thats-weird))))

(defrule ask-revenge-opinion
   (desired-activity cry)
   (not (desired-activity ~cry))
   (not (revenge-opinion ?))
   =>
   (assert (ui-state
      (type question)
      (id revenge-opinion)
      (selection-mode single)
      (options its-the-best its-pointless))))

(defrule ask-death-toll
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-the-best)
   (not (death-toll ?))
   =>
   (assert (ui-state
      (type question)
      (id death-toll)
      (selection-mode single)
      (options high moderate very-low))))

(defrule ask-most-important
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (not (most-important ?))
   =>
   (assert (ui-state
      (type question)
      (id most-important)
      (selection-mode single)
      (options love family power))))

(defrule ask-love-type
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important love)
   (not (love-type ?))
   =>
   (assert (ui-state
      (type question)
      (id love-type)
      (selection-mode single)
      (options stupid-immature stupid-mature jealous-obsession))))

(defrule ask-preferred-parent
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important family)
   (not (preferred-parent ?))
   =>
   (assert (ui-state
      (type question)
      (id preferred-parent)
      (selection-mode single)
      (options mum dad))))

(defrule ask-work-best-with
   (desired-activity cry)
   (not (desired-activity ~cry))
   (revenge-opinion its-pointless)
   (most-important power)
   (not (work-best-with ?))
   =>
   (assert (ui-state
      (type question)
      (id work-best-with)
      (selection-mode single)
      (options friends significant-other everyone-hates-me))))

(defrule ask-english-history
   (desired-activity swords)
   (not (desired-activity ~swords))
   (not (english-history ?))
   =>
   (assert (ui-state
      (type question)
      (id english-history)
      (selection-mode single)
      (options prefer-classics really-awesome unsure))))

(defrule ask-english-history-insistence
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history unsure)
   (not (english-history-insistence ?))
   =>
   (assert (ui-state
      (type question)
      (id english-history-insistence)
      (selection-mode single)
      (options fine-trust-you))))

(defrule infer-english-history-accepted-direct
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history really-awesome)
   (not (english-history-accepted ?))
   =>
   (assert (english-history-accepted yes)))

(defrule infer-english-history-accepted-persuaded
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history unsure)
   (english-history-insistence fine-trust-you)
   (not (english-history-accepted ?))
   =>
   (assert (english-history-accepted yes)))

(defrule ask-excommunication-exciting
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (not (excommunication-exciting ?))
   =>
   (assert (ui-state
      (type question)
      (id excommunication-exciting)
      (selection-mode single)
      (options wow-yes boring))))

(defrule ask-available-time
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (not (available-time ?))
   =>
   (assert (ui-state
      (type question)
      (id available-time)
      (selection-mode single)
      (options few-hours all-week))))

(defrule ask-character-alignment
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time few-hours)
   (not (character-alignment ?))
   =>
   (assert (ui-state
      (type question)
      (id character-alignment)
      (selection-mode single)
      (options good-guys bad-boys))))

(defrule ask-epic-preference
   (desired-activity swords)
   (not (desired-activity ~swords))
   (english-history-accepted yes)
   (excommunication-exciting boring)
   (available-time all-week)
   (not (epic-preference ?))
   =>
   (assert (ui-state
      (type question)
      (id epic-preference)
      (selection-mode single)
      (options coming-of-age lots-of-battles))))
