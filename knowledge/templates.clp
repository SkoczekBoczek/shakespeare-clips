; Szablon faktu ui-state do przekazywania obecnego stanu programu
(deftemplate ui-state
   (slot type
      (type SYMBOL)
      (allowed-symbols question conclusion))
   (slot id
      (type SYMBOL))
   (slot selection-mode
      (type SYMBOL)
      (allowed-symbols single multiple)
      (default single))
   (multislot options
      (type SYMBOL)))
