"""Vienādi rakstīti, dažādi izrunāti vārdi: izruna (Azure IPA) angļu audio sarakstam. Raksta forma: GB, US.
DEF = izruna tekstam; OTRA = otrs ieraksts (atslēga „vārds#2”) tikai norādītajiem id (v:<id> vārds, d:<id> daudzskaitlis, k:<id> kartīte); VARDKOPAS = izruna vienam vārdam garākā tekstā."""
DEF={ # vārds (bez artikula) -> (GB, US)
'lead':('liːd','lid'),'leads':('liːdz','lidz'),'live':('lɪv','lɪv'),'read':('ɹiːd','ɹid'),'close':('kləʊz','kloʊz'),'closer':('ˈkləʊsə','ˈkloʊsɚ'),
'use':('juːz','juz'),'uses':('ˈjuːsɪz','ˈjusəz'),'wind':('waɪnd','waɪnd'),'winds':('wɪndz','wɪndz'),'tear':('tɛə','tɛɹ'),'tears':('tɪəz','tɪɹz'),
'bow':('bəʊ','boʊ'),'bows':('bəʊz','boʊz'),'row':('ɹəʊ','ɹoʊ'),'rows':('ɹəʊz','ɹoʊz'),'sow':('səʊ','soʊ'),'wound':('wuːnd','wund'),'wounds':('wuːndz','wundz'),
'minute':('ˈmɪnɪt','ˈmɪnət'),'minutes':('ˈmɪnɪts','ˈmɪnəts'),'house':('haʊs','haʊs'),'mouth':('maʊθ','maʊθ'),
'record':('ɹɪˈkɔːd','ɹɪˈkɔɹd'),'records':('ˈɹɛkɔːdz','ˈɹɛkɚdz'),'object':('əbˈdʒɛkt','əbˈdʒɛkt'),'objects':('ˈɒbdʒɪkts','ˈɑbdʒɛkts'),
'present':('ˈpɹɛzənt','ˈpɹɛzənt'),'presents':('ˈpɹɛzənts','ˈpɹɛzənts'),'contract':('ˈkɒntɹækt','ˈkɑntɹækt'),'contracts':('ˈkɒntɹækts','ˈkɑntɹækts'),
'content':('ˈkɒntɛnt','ˈkɑntɛnt'),'contents':('ˈkɒntɛnts','ˈkɑntɛnts'),'contest':('kənˈtɛst','kənˈtɛst'),'contrasts':('ˈkɒntɹɑːsts','ˈkɑntɹæsts'),'conflicts':('ˈkɒnflɪkts','ˈkɑnflɪkts'),
'project':('ˈpɹɒdʒɛkt','ˈpɹɑdʒɛkt'),'projects':('ˈpɹɒdʒɛkts','ˈpɹɑdʒɛkts'),'refuse':('ɹɪˈfjuːz','ɹɪˈfjuz'),'produce':('pɹəˈdjuːs','pɹəˈdus'),'progress':('ˈpɹəʊgɹɛs','ˈpɹɑgɹɛs'),
'permit':('pəˈmɪt','pɚˈmɪt'),'permits':('ˈpɜːmɪts','ˈpɝmɪts'),'subject':('ˈsʌbdʒɪkt','ˈsʌbdʒɪkt'),'subjects':('ˈsʌbdʒɪkts','ˈsʌbdʒɪkts'),'protest':('pɹəˈtɛst','pɹəˈtɛst'),'protests':('ˈpɹəʊtɛsts','ˈpɹoʊtɛsts'),
'increase':('ɪnˈkɹiːs','ɪnˈkɹis'),'increases':('ˈɪnkɹiːsɪz','ˈɪnkɹisəz'),'decreases':('ˈdiːkɹiːsɪz','ˈdikɹisəz'),'export':('ɪkˈspɔːt','ɪkˈspɔɹt'),'exports':('ˈɛkspɔːts','ˈɛkspɔɹts'),'import':('ɪmˈpɔːt','ɪmˈpɔɹt'),'imports':('ˈɪmpɔːts','ˈɪmpɔɹts'),
'moderate':('ˈmɒdəɹət','ˈmɑdɚət'),'separate':('ˈsɛpɹət','ˈsɛpɹət'),'estimate':('ˈɛstɪmeɪt','ˈɛstəmeɪt'),'graduate':('ˈgɹædʒueɪt','ˈgɹædʒueɪt'),
'excuse':('ɪkˈskjuːz','ɪkˈskjuz'),'abuse':('əˈbjuːz','əˈbjuz'),'perfect':('ˈpɜːfɪkt','ˈpɝfɪkt'),'alternate':('ˈɔːltəneɪt','ˈɔltɚneɪt'),'deliberate':('dɪˈlɪbəɹət','dɪˈlɪbɚət'),
'appropriate':('əˈpɹəʊpɹiət','əˈpɹoʊpɹiət'),'approximate':('əˈpɹɒksɪmət','əˈpɹɑksəmət'),'rebels':('ˈɹɛbəlz','ˈɹɛbəlz'),'insult':('ɪnˈsʌlt','ɪnˈsʌlt'),'insults':('ˈɪnsʌlts','ˈɪnsʌlts'),
'transfer':('tɹænsˈfɜː','tɹænsˈfɝ'),'transport':('ˈtɹænspɔːt','ˈtɹænspɔɹt'),'invalid':('ɪnˈvælɪd','ɪnˈvæləd'),'intimate':('ˈɪntɪmət','ˈɪntəmət'),'delegates':('ˈdɛlɪgəts','ˈdɛləgəts'),
'extract':('ˈɛkstɹækt','ˈɛkstɹækt'),'extracts':('ˈɛkstɹækts','ˈɛkstɹækts'),'suspect':('səˈspɛkt','səˈspɛkt'),'convict':('kənˈvɪkt','kənˈvɪkt'),'upset':('ʌpˈsɛt','ʌpˈsɛt'),
'attribute':('ˈætɹɪbjuːt','ˈætɹəbjut'),'attributes':('ˈætɹɪbjuːts','ˈætɹəbjuts'),'combine':('kəmˈbaɪn','kəmˈbaɪn'),'combines':('ˈkɒmbaɪnz','ˈkɑmbaɪnz'),'complex':('ˈkɒmplɛks','ˈkɑmplɛks'),
'conscript':('kənˈskɹɪpt','kənˈskɹɪpt'),'construct':('kənˈstɹʌkt','kənˈstɹʌkt'),'convert':('kənˈvɜːt','kənˈvɝt'),'coordinate':('kəʊˈɔːdɪneɪt','koʊˈɔɹdəneɪt'),'defect':('ˈdiːfɛkt','ˈdifɛkt'),'defects':('ˈdiːfɛkts','ˈdifɛkts'),
'degenerate':('dɪˈdʒɛnəɹeɪt','dɪˈdʒɛnɚeɪt'),'desolate':('ˈdɛsələt','ˈdɛsələt'),'dictate':('dɪkˈteɪt','ˈdɪkteɪt'),'digest':('daɪˈdʒɛst','daɪˈdʒɛst'),'discharge':('dɪsˈtʃɑːdʒ','dɪsˈtʃɑɹdʒ'),'discount':('ˈdɪskaʊnt','ˈdɪskaʊnt'),'discounts':('ˈdɪskaʊnts','ˈdɪskaʊnts'),
'duplicate':('ˈdjuːplɪkeɪt','ˈdupləkeɪt'),'entrances':('ˈɛntɹənsɪz','ˈɛntɹənsəz'),'exploit':('ɪkˈsplɔɪt','ɪkˈsplɔɪt'),'ferment':('fəˈmɛnt','fɚˈmɛnt'),'impact':('ˈɪmpækt','ˈɪmpækt'),'impacts':('ˈɪmpækts','ˈɪmpækts'),
'implant':('ɪmˈplɑːnt','ɪmˈplænt'),'imprints':('ˈɪmpɹɪnts','ˈɪmpɹɪnts'),'impress':('ɪmˈpɹɛs','ɪmˈpɹɛs'),'initiate':('ɪˈnɪʃieɪt','ɪˈnɪʃieɪt'),'insert':('ɪnˈsɜːt','ɪnˈsɝt'),'interns':('ˈɪntɜːnz','ˈɪntɝnz'),'invite':('ɪnˈvaɪt','ɪnˈvaɪt'),'legitimate':('lɪˈdʒɪtɪmət','ləˈdʒɪtəmət'),
'overhauls':('ˈəʊvəhɔːlz','ˈoʊvɚhɔlz'),'perfumes':('ˈpɜːfjuːmz','pɚˈfjumz'),'rebound':('ɹɪˈbaʊnd','ɹɪˈbaʊnd'),'recall':('ɹɪˈkɔːl','ɹɪˈkɔl'),'reject':('ɹɪˈdʒɛkt','ɹɪˈdʒɛkt'),'rewrite':('ɹiːˈɹaɪt','ɹiˈɹaɪt'),'rethink':('ɹiːˈθɪŋk','ɹiˈθɪŋk'),
'subordinate':('səˈbɔːdɪneɪt','səˈbɔɹdəneɪt'),'survey':('səˈveɪ','sɚˈveɪ'),'surveys':('ˈsɜːveɪz','ˈsɝveɪz'),'torment':('ˈtɔːmɛnt','ˈtɔɹmɛnt'),'underline':('ˌʌndəˈlaɪn','ˈʌndɚlaɪn'),'conjugate':('ˈkɒndʒʊgeɪt','ˈkɑndʒəgeɪt'),
'analyses':('əˈnæləsiːz','əˈnæləsiz'),'diagnoses':('ˌdaɪəgˈnəʊsiːz','ˌdaɪəgˈnoʊsiz'),'bases':('ˈbeɪsiːz','ˈbeɪsiz'),'axes':('ˈæksiːz','ˈæksiz'),
}
ARTIKULS={ # ar artiklu: lietvārds, ja izruna nav tā pati, kas DEF
'use':('juːs','jus'),'tear':('tɪə','tɪɹ'),'wind':('wɪnd','wɪnd'),'record':('ˈɹɛkɔːd','ˈɹɛkɚd'),'object':('ˈɒbdʒɪkt','ˈɑbdʒɛkt'),'permit':('ˈpɜːmɪt','ˈpɝmɪt'),'protest':('ˈpɹəʊtɛst','ˈpɹoʊtɛst'),
'increase':('ˈɪnkɹiːs','ˈɪnkɹis'),'export':('ˈɛkspɔːt','ˈɛkspɔɹt'),'import':('ˈɪmpɔːt','ˈɪmpɔɹt'),'insult':('ˈɪnsʌlt','ˈɪnsʌlt'),'survey':('ˈsɜːveɪ','ˈsɝveɪ'),'combine':('ˈkɒmbaɪn','ˈkɑmbaɪn'),
'rebel':('ˈɹɛbəl','ˈɹɛbəl'),'delegate':('ˈdɛlɪgət','ˈdɛləgət'),'decrease':('ˈdiːkɹiːs','ˈdikɹis'),'entrance':('ˈɛntɹəns','ˈɛntɹəns'),'intern':('ˈɪntɜːn','ˈɪntɝn'),'conflict':('ˈkɒnflɪkt','ˈkɑnflɪkt'),'contrast':('ˈkɒntɹɑːst','ˈkɑntɹæst'),'perfume':('ˈpɜːfjuːm','pɚˈfjum'),
}
OTRA={ # vārds -> (GB, US, kam)
'axes':('ˈæksɪz','ˈæksəz',['d:b1:231']),
'lead':('lɛd','lɛd',['v:b1:458']),'live':('laɪv','laɪv',['v:b1:3553']),'present':('pɹɪˈzɛnt','pɹɪˈzɛnt',['v:b1:3606','v:b2:1335']),'moderate':('ˈmɒdəɹeɪt','ˈmɑdɚeɪt',['v:b2:1335']),
'separate':('ˈsɛpəɹeɪt','ˈsɛpɚeɪt',['v:b1:2911']),'progress':('pɹəˈgɹɛs','pɹəˈgɹɛs',['v:b2:821']),'perfect':('pəˈfɛkt','pɚˈfɛkt',['v:c1:533']),'deliberate':('dɪˈlɪbəɹeɪt','dɪˈlɪbɚeɪt',['v:c1:222']),
'torment':('tɔːˈmɛnt','tɔɹˈmɛnt',['v:b1:2188']),'transport':('tɹænˈspɔːt','tɹænˈspɔɹt',['v:b1:277']),'object':('ˈɒbdʒɪkt','ˈɑbdʒɛkt',['k:a2:569']),'tear':('tɪə','tɪɹ',['k:a2:1461']),'wind':('wɪnd','wɪnd',['k:a1:663']),
'contest':('ˈkɒntɛst','ˈkɑntɛst',['k:c1:13']),'survey':('ˈsɜːveɪ','ˈsɝveɪ',['k:b1:3698']),
}
_l=('lɛd','lɛd');_w=('wɪnd','wɪnd');_u=('juːst','just');_un=('juːs','jus')
_b=('ˈbeɪsɪz','ˈbeɪsəz')
VARDKOPAS=[('military bases','bases',_b),('naval bases','bases',_b),('lead content','lead',_l),('containing lead','lead',_l),('lead into','lead',DEF['lead']),('refuse collection','refuse',('ˈɹɛfjuːs','ˈɹɛfjus')),('a wind orchestra','wind',_w),('wind orchestras','wind',_w),
('live on','live',DEF['live']),('Long live!','live',DEF['live']),('He lives alone.','lives',('lɪvz','lɪvz')),('He lives above me.','lives',('lɪvz','lɪvz')),('a bow tie','bow',DEF['bow']),('bow ties','bow',DEF['bow']),('a right to object','object',DEF['object']),
('used to','used',_u),('get used to','used',_u),('content oneself with','content',('kənˈtɛnt','kənˈtɛnt')),('lacking in content','content',DEF['content']),('rich in content','content',DEF['content']),('read aloud','read',DEF['read']),('read through','read',DEF['read']),('Read along, please!','read',DEF['read']),
('use up','use',DEF['use']),('make use of','use',_un),('be of use','use',_un),("That's not much use to me.",'use',_un),('Shake before use!','use',_un),('be present','present',DEF['present']),('at present','present',DEF['present']),('all present','present',DEF['present']),('give as a present','present',DEF['present']),
('wear and tear','tear',DEF['tear']),('child abuse','abuse',('əˈbjuːs','əˈbjus')),('Please close the door!','close',DEF['close']),("There's a draught. Please close the window!",'close',DEF['close']),("There's a draft. Please close the window!",'close',DEF['close'])]
ARTDEF='lead bow row wound minute present project contract subject extract attribute discount defect impact transport'.split()   # ar artiklu (a lead) lieto to pašu izrunu, kas DEF
