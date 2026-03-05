from django.db import models


class Channel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    recorderid = models.ForeignKey('Recorder', models.DO_NOTHING, db_column='RecorderID')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50)  # Field name made lowercase.
    label = models.CharField(db_column='Label', max_length=200)  # Field name made lowercase.
    quantityid = models.ForeignKey('Quantity', models.DO_NOTHING, db_column='QuantityID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Channel'
        unique_together = (('recorderid', 'name'),)


class Datalogstamp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sourceid = models.ForeignKey('Source', models.DO_NOTHING, db_column='SourceID')  # Field name made lowercase.
    timestamputc = models.DateTimeField(db_column='TimestampUTC')  # Field name made lowercase.
    timestampsourcelt = models.DateTimeField(db_column='TimestampSourceLT')  # Field name made lowercase.
    fractionofasecond = models.FloatField(db_column='FractionOfASecond')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DataLogStamp'
        # ordering=['-timestampsourcelt']


class Datalog(models.Model):
    datalogstampid = models.ForeignKey('Datalogstamp', db_column='DataLogStampID', on_delete=models.CASCADE,
                                       related_name='datalogstamp_datalog', )  # Field name made lowercase.
    value = models.FloatField(db_column='Value', blank=True, null=True)  # Field name made lowercase.
    quantityid = models.ForeignKey('Quantity', models.DO_NOTHING, db_column='QuantityID')  # Field name made lowercase.
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DataLog'


class Defaultlabelquantity(models.Model):
    label = models.CharField(db_column='Label', max_length=200)  # Field name made lowercase.
    phaselabeltypeid = models.ForeignKey('Phaselabeltype', models.DO_NOTHING, db_column='PhaseLabelTypeID', blank=True,
                                         null=True)  # Field name made lowercase.
    quantityid = models.ForeignKey('Quantity', models.DO_NOTHING, db_column='QuantityID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DefaultLabelQuantity'
        unique_together = (('label', 'phaselabeltypeid'),)


class Device(models.Model):
    id = models.OneToOneField('Source', models.DO_NOTHING, db_column='ID',
                              primary_key=True)  # Field name made lowercase.
    revision = models.CharField(db_column='Revision', max_length=200, blank=True,
                                null=True)  # Field name made lowercase.
    template = models.CharField(db_column='Template', max_length=500, blank=True,
                                null=True)  # Field name made lowercase.
    owner = models.CharField(db_column='Owner', max_length=500, blank=True, null=True)  # Field name made lowercase.
    tag1 = models.CharField(db_column='Tag1', max_length=500, blank=True, null=True)  # Field name made lowercase.
    tag2 = models.CharField(db_column='Tag2', max_length=500, blank=True, null=True)  # Field name made lowercase.
    phaselabeltypeid = models.ForeignKey('Phaselabeltype', models.DO_NOTHING, db_column='PhaseLabelTypeID', blank=True,
                                         null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Device'


# class Eventacknowledgement(models.Model):
#     eventlogid = models.ForeignKey('Eventlog', models.DO_NOTHING, db_column='EventLogID')  # Field name made lowercase.
#     acktimeutc = models.DateTimeField(db_column='AckTimeUTC')  # Field name made lowercase.
#     username = models.CharField(db_column='UserName', max_length=200, blank=True,
#                                 null=True)  # Field name made lowercase.
#     remark = models.CharField(db_column='Remark', max_length=2000, blank=True, null=True)  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'EventAcknowledgement'
#
#
# class Eventlog(models.Model):
#     id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
#     sourceid = models.ForeignKey('Source', models.DO_NOTHING, db_column='SourceID')  # Field name made lowercase.
#     timestamputc = models.DateTimeField(db_column='TimestampUTC')  # Field name made lowercase.
#     timestampsourcelt = models.DateTimeField(db_column='TimestampSourceLT')  # Field name made lowercase.
#     fractionofasecond = models.FloatField(db_column='FractionOfASecond')  # Field name made lowercase.
#     priority = models.SmallIntegerField(db_column='Priority', blank=True, null=True)  # Field name made lowercase.
#     causeid = models.ForeignKey('Eventstring', models.DO_NOTHING, db_column='CauseID', blank=True,
#                                 null=True)  # Field name made lowercase.
#     causevalueid = models.ForeignKey('Eventstring', models.DO_NOTHING, db_column='CauseValueID', blank=True,
#                                      null=True)  # Field name made lowercase.
#     effectid = models.ForeignKey('Eventstring', models.DO_NOTHING, db_column='EffectID', blank=True,
#                                  null=True)  # Field name made lowercase.
#     effectvalueid = models.ForeignKey('Eventstring', models.DO_NOTHING, db_column='EffectValueID', blank=True,
#                                       null=True)  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'EventLog'
#
#
# class Eventstring(models.Model):
#     id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
#     string = models.CharField(db_column='String', max_length=3998)  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'EventString'


class InternalFkDefinitionStorage(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    fk_name = models.CharField(db_column='FK_Name', max_length=250)  # Field name made lowercase.
    fk_creationstatement = models.TextField(db_column='FK_CreationStatement')  # Field name made lowercase.
    fk_destructionstatement = models.TextField(db_column='FK_DestructionStatement')  # Field name made lowercase.
    table_truncationstatement = models.TextField(db_column='Table_TruncationStatement')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Internal_FK_Definition_Storage'


class Namespace(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', unique=True, max_length=400)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=2000, blank=True,
                                   null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Namespace'


# class PqEvents(models.Model):
#     eventid = models.AutoField(db_column='EventId', primary_key=True)  # Field name made lowercase.
#     sourceid = models.IntegerField(db_column='SourceId')  # Field name made lowercase.
#     type = models.CharField(db_column='Type', max_length=100)  # Field name made lowercase.
#     starttimestamputc = models.DateTimeField(db_column='StartTimeStampUtc')  # Field name made lowercase.
#     endtimestamputc = models.DateTimeField(db_column='EndTimeStampUtc')  # Field name made lowercase.
#     startfractionofasecond = models.FloatField(db_column='StartFractionOfASecond')  # Field name made lowercase.
#     endfractionofasecond = models.FloatField(db_column='EndFractionOfASecond')  # Field name made lowercase.
#     startdatalogstampid = models.IntegerField(db_column='StartDataLogStampId', blank=True,
#                                               null=True)  # Field name made lowercase.
#     enddatalogstampid = models.IntegerField(db_column='EndDataLogStampId', blank=True,
#                                             null=True)  # Field name made lowercase.
#     eventduration = models.FloatField(db_column='EventDuration', blank=True, null=True)  # Field name made lowercase.
#     magnitude = models.FloatField(db_column='Magnitude', blank=True, null=True)  # Field name made lowercase.
#     severity = models.FloatField(db_column='Severity', blank=True, null=True)  # Field name made lowercase.
#     worstphase = models.CharField(db_column='WorstPhase', max_length=10, blank=True,
#                                   null=True)  # Field name made lowercase.
#     subtype = models.CharField(db_column='SubType', max_length=25, blank=True, null=True)  # Field name made lowercase.
#     collectorname = models.CharField(db_column='CollectorName', max_length=100)  # Field name made lowercase.
#     isorphan = models.BooleanField(db_column='IsOrphan')  # Field name made lowercase.
#     eventlogid = models.IntegerField(db_column='EventLogID')  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'PQ_Events'
#
#
# class PqEventstoreprocess(models.Model):
#     eventid = models.IntegerField(db_column='EventId', primary_key=True)  # Field name made lowercase.
#     expirydateutc = models.DateTimeField(db_column='ExpiryDateUtc')  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'PQ_EventsToReprocess'
#
#
# class PqIncidenteventmap(models.Model):
#     reportid = models.ForeignKey('PqIncidents', models.DO_NOTHING, db_column='ReportId',
#                                  primary_key=True)  # Field name made lowercase.
#     incidentid = models.ForeignKey('PqIncidents', models.DO_NOTHING,
#                                    db_column='IncidentId')  # Field name made lowercase.
#     eventid = models.CharField(db_column='EventId', max_length=100)  # Field name made lowercase.
#     eventsequence = models.IntegerField(db_column='EventSequence')  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'PQ_IncidentEventMap'
#         unique_together = (('reportid', 'incidentid', 'eventid'),)
#
#
# class PqIncidents(models.Model):
#     incidentid = models.IntegerField(db_column='IncidentId', primary_key=True)  # Field name made lowercase.
#     representativepqeventid = models.IntegerField(db_column='RepresentativePQEventId', blank=True,
#                                                   null=True)  # Field name made lowercase.
#     reportid = models.CharField(db_column='ReportId', max_length=100)  # Field name made lowercase.
#     expirytimestamp = models.DateTimeField(db_column='ExpiryTimeStamp')  # Field name made lowercase.
#
#     class Meta:
#         managed = False
#         db_table = 'PQ_Incidents'
#         unique_together = (('incidentid', 'reportid'),)


class Phaselabeltype(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    phaselabels = models.CharField(db_column='PhaseLabels', unique=True, max_length=200)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=500, blank=True,
                                   null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PhaseLabelType'


class Quantity(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', unique=True, max_length=200)  # Field name made lowercase.
    base = models.CharField(db_column='Base', max_length=200, blank=True, null=True)  # Field name made lowercase.
    unit = models.CharField(db_column='Unit', max_length=200, blank=True, null=True)  # Field name made lowercase.
    phase = models.CharField(db_column='Phase', max_length=200, blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=200, blank=True, null=True)  # Field name made lowercase.
    direction = models.CharField(db_column='Direction', max_length=200, blank=True,
                                 null=True)  # Field name made lowercase.
    misc = models.CharField(db_column='Misc', max_length=200, blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=200, blank=True,
                                   null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Quantity'


class RvwSprocviewproviderArgument(models.Model):
    reportid = models.CharField(db_column='ReportID', max_length=50)  # Field name made lowercase.
    argument = models.CharField(db_column='Argument', max_length=100)  # Field name made lowercase.
    property = models.CharField(db_column='Property', max_length=100, blank=True,
                                null=True)  # Field name made lowercase.
    value = models.CharField(db_column='Value', max_length=3500)  # Field name made lowercase.
    createtime = models.DateTimeField(db_column='CreateTime')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RVW_SprocViewProvider_Argument'


class Recorder(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sourceid = models.ForeignKey('Source', models.DO_NOTHING, db_column='SourceID')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50)  # Field name made lowercase.
    label = models.CharField(db_column='Label', max_length=200)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Recorder'
        unique_together = (('sourceid', 'name'),)


class Recorderstate(models.Model):
    recorderid = models.ForeignKey(Recorder, models.DO_NOTHING, db_column='RecorderID')  # Field name made lowercase.
    lastknownposition = models.IntegerField(db_column='LastKnownPosition', blank=True,
                                            null=True)  # Field name made lowercase.
    lasttimestamputc = models.DateTimeField(db_column='LastTimestampUTC', blank=True,
                                            null=True)  # Field name made lowercase.
    lastfracofasec = models.FloatField(db_column='LastFracOfASec', blank=True, null=True)  # Field name made lowercase.
    logregister = models.IntegerField(db_column='LogRegister', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RecorderState'


class Registry(models.Model):
    machine = models.CharField(db_column='Machine', max_length=100, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', unique=True, max_length=100)  # Field name made lowercase.
    value = models.CharField(db_column='Value', max_length=1000, blank=True, null=True)  # Field name made lowercase.
    readonly = models.BooleanField(db_column='ReadOnly')  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=1000, blank=True,
                                   null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Registry'


class Source(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=250)  # Field name made lowercase.
    namespaceid = models.ForeignKey(Namespace, models.DO_NOTHING, db_column='NamespaceID')  # Field name made lowercase.
    sourcetypeid = models.ForeignKey('Sourcetype', models.DO_NOTHING,
                                     db_column='SourceTypeID')  # Field name made lowercase.
    timezoneid = models.ForeignKey('Timezone', models.DO_NOTHING, db_column='TimeZoneID', blank=True,
                                   null=True)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=2000, blank=True,
                                   null=True)  # Field name made lowercase.
    signature = models.CharField(db_column='Signature', max_length=200, blank=True,
                                 null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Source'
        unique_together = (('name', 'namespaceid'),)
        ordering = ['id']

    def __str__(self):
        return self.name


class Sourcestate(models.Model):
    sourceid = models.OneToOneField(Source, models.DO_NOTHING, db_column='SourceID',
                                    primary_key=True)  # Field name made lowercase.
    timeoflastcomm = models.DateTimeField(db_column='TimeOfLastComm')  # Field name made lowercase.
    commfreqsec = models.IntegerField(db_column='CommFreqSec', blank=True, null=True)  # Field name made lowercase.
    setupcounter = models.IntegerField(db_column='SetupCounter', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SourceState'


class Sourcetype(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=200)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SourceType'


class Timezone(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    displayname = models.CharField(db_column='DisplayName', unique=True, max_length=400)  # Field name made lowercase.
    bias = models.SmallIntegerField(db_column='Bias')  # Field name made lowercase.
    daylightbias = models.SmallIntegerField(db_column='DaylightBias')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TimeZone'


class Waveformlog(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sourceid = models.ForeignKey(Source, models.DO_NOTHING, db_column='SourceID')  # Field name made lowercase.
    timestamputc = models.DateTimeField(db_column='TimestampUTC')  # Field name made lowercase.
    timestampsourcelt = models.DateTimeField(db_column='TimestampSourceLT')  # Field name made lowercase.
    fractionofasecond = models.FloatField(db_column='FractionOfASecond')  # Field name made lowercase.
    quantityid = models.ForeignKey(Quantity, models.DO_NOTHING, db_column='QuantityID')  # Field name made lowercase.
    timeoftriggerutc = models.DateTimeField(db_column='TimeOfTriggerUTC')  # Field name made lowercase.
    triggerfracofasec = models.FloatField(db_column='TriggerFracOfASec')  # Field name made lowercase.
    timeoffirstpointutc = models.DateTimeField(db_column='TimeOfFirstPointUTC')  # Field name made lowercase.
    firstfracofasec = models.FloatField(db_column='FirstFracOfASec')  # Field name made lowercase.
    samplingfrequency = models.FloatField(db_column='SamplingFrequency', blank=True,
                                          null=True)  # Field name made lowercase.
    scale = models.FloatField(db_column='Scale', blank=True, null=True)  # Field name made lowercase.
    offset = models.IntegerField(db_column='Offset', blank=True, null=True)  # Field name made lowercase.
    datapointtype = models.CharField(db_column='DataPointType', max_length=10, blank=True,
                                     null=True)  # Field name made lowercase.
    samples = models.BinaryField(db_column='Samples', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'WaveformLog'


class Pwrmdatabasebuild(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    rev = models.CharField(db_column='Rev', max_length=1000)  # Field name made lowercase.
    appliedutc = models.DateTimeField(db_column='AppliedUTC', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pwrmDatabaseBuild'


class Sysdiagrams(models.Model):
    name = models.CharField(max_length=128)
    principal_id = models.IntegerField()
    diagram_id = models.AutoField(primary_key=True)
    version = models.IntegerField(blank=True, null=True)
    definition = models.BinaryField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sysdiagrams'
        unique_together = (('principal_id', 'name'),)
