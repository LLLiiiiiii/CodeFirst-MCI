# PR Annotation: 3118419390

## 📊 PR Metadata

- **PR ID:** 3118419390
- **PR Number:** #3944
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/spring-projects/spring-kafka/pull/3944

## 📈 Code Change Statistics

- **Files Changed:** 15
  - Source files: 6
  - Test files: 5
  - Doc files: 3
  - Config files: 1
- **Lines:** +781 / -62 (total churn: 843)
- **File types:** .java:11|.adoc:3|.gradle:1

---

## 📝 PR Title

```
support per-record observations in batch listeners
```

## 📄 PR Description (Body)

```
Don't know if i am doing the right approach here, but.



- support per-record observations in batch listeners

- document recordObservationsInBatch container property

- describe new option in the change history

- add integration test for per-record observations





Related to https://github.com/spring-projects/spring-kafka/issues/3872#issuecomment-2891259642
```

---

## 📁 Files Changed

spring-kafka-docs/src/main/antora/modules/ROOT/pages/kafka/micrometer.adoc|spring-kafka-docs/src/main/antora/modules/ROOT/pages/whats-new.adoc|spring-kafka/src/main/java/org/springframework/kafka/listener/ContainerProperties.java|spring-kafka/src/main/java/org/springframework/kafka/listener/KafkaMessageListenerContainer.java|spring-kafka/src/test/java/org/springframework/kafka/support/micrometer/BatchIndividualRecordObservationTests.java|spring-kafka/src/test/java/org/springframework/kafka/support/micrometer/ObservationIntegrationTests.java|build.gradle|spring-kafka-docs/src/main/antora/modules/ROOT/pages/kafka/receiving-messages/message-listener-container.adoc|spring-kafka/src/main/java/org/springframework/kafka/listener/AbstractMessageListenerContainer.java|spring-kafka/src/main/java/org/springframework/kafka/listener/CompositeRecordInterceptor.java|spring-kafka/src/main/java/org/springframework/kafka/listener/adapter/MessagingMessageListenerAdapter.java|spring-kafka/src/main/java/org/springframework/kafka/support/serializer/DelegatingByTypeSerializer.java|spring-kafka/src/test/java/org/springframework/kafka/listener/KafkaMessageListenerContainerTests.java|spring-kafka/src/test/java/org/springframework/kafka/support/micrometer/ObservationTests.java|spring-kafka/src/test/java/org/springframework/kafka/support/serializer/DelegatingSerializationTests.java

---

## 🔧 Code Patches (Full Diffs)

@@ -119,3 +119,28 @@ The `record` property in both observation contexts contains the `ConsumerRecord`
 The sender and receiver contexts `remoteServiceName` properties are set to the Kafka `clusterId` property; this is retrieved by a `KafkaAdmin`.
 If, for some reason - perhaps lack of admin permissions, you cannot retrieve the cluster id, starting with version 3.1, you can set a manual `clusterId` on the `KafkaAdmin` and inject it into ``KafkaTemplate``s and listener containers.
 When it is `null` (default), the admin will invoke the `describeCluster` admin operation to retrieve it from the broker.
+
+[[batch-listener-obs]]
+=== Batch Listener Observations
+
+When using a batch listener, by default, no observations are created, even if a `ObservationRegistry` is present.
+This is because the scope of an observation is tied to the thread, and with a batch listener, there is no one-to-one mapping between an observation and a record.
+
+To enable per-record observations in a batch listener, set the container factory property `recordObservationsInBatch` to `true`.
+
+[source,java]
+----
+@Bean
+ConcurrentKafkaListenerContainerFactory<?, ?> kafkaListenerContainerFactory(
+        ConcurrentKafkaListenerContainerFactoryConfigurer configurer,
+        ConsumerFactory<Object, Object> kafkaConsumerFactory) {
+
+    ConcurrentKafkaListenerContainerFactory<Object, Object> factory = new ConcurrentKafkaListenerContainerFactory<>();
+    configurer.configure(factory, kafkaConsumerFactory);
+    factory.getContainerProperties().setRecordObservationsInBatch(true);
+    return factory;
+}
+----
+
+When this property is `true`, an observation will be created for each record in the batch, but the observation is not propagated to the listener method.
+This allows you to have visibility into the processing of each record, even within a batch context.
\ No newline at end of file
---FILE---
@@ -76,3 +76,9 @@ For details, see xref:kafka/receiving-messages/rebalance-listeners.adoc#new-reba
 
 The `DefaultKafkaHeaderMapper` and `SimpleKafkaHeaderMapper` support multi-value header mapping for Kafka records.
 More details are available in xref:kafka/headers.adoc#multi-value-header[Support multi-value header mapping].
+
+[[x40-batch-observability]]
+=== Per-Record Observation in Batch Listeners
+
+It is now possible to get an observation for each record when using a batch listener.
+See xref:kafka/micrometer.adoc#batch-listener-obs[Observability for Batch Listeners] for more information.
---FILE---
@@ -310,6 +310,8 @@ public enum EOSMode {
 
 	private boolean restartAfterAuthExceptions;
 
+	private boolean recordObservationsInBatch;
+
 	/**
 	 * Create properties for a container that will subscribe to the specified topics.
 	 * @param topics the topics.
@@ -1091,6 +1093,27 @@ public void setRestartAfterAuthExceptions(boolean restartAfterAuthExceptions) {
 		this.restartAfterAuthExceptions = restartAfterAuthExceptions;
 	}
 
+	/**
+	 * When true, and a batch listener is configured with observation enabled, an observation
+	 * will be started for each record in the batch.
+	 * @return recordObservationsInBatch.
+	 * @since 4.0
+	 */
+	public boolean isRecordObservationsInBatch() {
+		return this.recordObservationsInBatch;
+	}
+
+	/**
+	 * Set whether to enable individual record observations in a batch.
+	 * When true, and a batch listener is configured with observation enabled, an observation
+	 * will be started for each record in the batch. Default false.
+	 * @param recordObservationsInBatch true to enable individual record observations.
+	 * @since 4.0
+	 */
+	public void setRecordObservationsInBatch(boolean recordObservationsInBatch) {
+		this.recordObservationsInBatch = recordObservationsInBatch;
+	}
+
 	@Override
 	public String toString() {
 		return "ContainerProperties ["
@@ -1141,6 +1164,7 @@ public String toString() {
 						? "\n observationRegistry=" + this.observationRegistry
 						: "")
 				+ "\n restartAfterAuthExceptions=" + this.restartAfterAuthExceptions
+				+ "\n recordObservationsInBatch=" + this.recordObservationsInBatch
 				+ "\n]";
 	}
 
---FILE---
@@ -898,7 +898,7 @@ private final class ListenerConsumer implements SchedulingAwareRunnable, Consume
 				this.isBatchListener = true;
 				this.wantsFullRecords = this.batchListener.wantsPollResult();
 				this.pollThreadStateProcessor = setUpPollProcessor(true);
-				this.observationEnabled = false;
+				this.observationEnabled =  this.containerProperties.isObservationEnabled() && this.containerProperties.isRecordObservationsInBatch();
 			}
 			else if (listener instanceof MessageListener) {
 				this.listener = (MessageListener<K, V>) listener;
@@ -2423,6 +2423,21 @@ private void ackBatch(final ConsumerRecords<K, V> records) throws InterruptedExc
 			}
 		}
 
+		private void invokeBatchWithIndividualRecordObservation(List<ConsumerRecord<K, V>> recordList) {
+			// Create individual observations for each record without scopes
+			for (ConsumerRecord<K, V> record : recordList) {
+				Observation observation = KafkaListenerObservation.LISTENER_OBSERVATION.observation(
+						this.containerProperties.getObservationConvention(),
+							DefaultKafkaListenerObservationConvention.INSTANCE,
+							() -> new KafkaRecordReceiverContext(record, getListenerId(), getClientId(), this.consumerGroupId,
+									this::clusterId),
+							this.observationRegistry);
+				observation.observe(() -> {
+					this.logger.debug(() -> "Observing record in batch: " + KafkaUtils.format(record));
+				});
+			}
+		}
+
 		private void invokeBatchOnMessageWithRecordsOrList(final ConsumerRecords<K, V> recordsArg,
 				List<ConsumerRecord<K, V>> recordListArg) {
 
@@ -2443,7 +2458,13 @@ private void invokeBatchOnMessageWithRecordsOrList(final ConsumerRecords<K, V> r
 				}
 			}
 			Object sample = startMicrometerSample();
+
+
 			try {
+				if (this.observationEnabled) {
+					invokeBatchWithIndividualRecordObservation(recordList);
+				}
+
 				if (this.wantsFullRecords) {
 					Objects.requireNonNull(this.batchListener).onMessage(records, // NOSONAR
 							this.isAnyManualAck
---FILE---
@@ -0,0 +1,378 @@
+/*
+ * Copyright 2025 the original author or authors.
+ *
+ * Licensed under the Apache License, Version 2.0 (the "License");
+ * you may not use this file except in compliance with the License.
+ * You may obtain a copy of the License at
+ *
+ *      https://www.apache.org/licenses/LICENSE-2.0
+ *
+ * Unless required by applicable law or agreed to in writing, software
+ * distributed under the License is distributed on an "AS IS" BASIS,
+ * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
+ * See the License for the specific language governing permissions and
+ * limitations under the License.
+ */
+
+package org.springframework.kafka.support.micrometer;
+
+import java.util.ArrayList;
+import java.util.Arrays;
+import java.util.List;
+import java.util.concurrent.CountDownLatch;
+import java.util.concurrent.TimeUnit;
+import java.util.concurrent.atomic.AtomicInteger;
+
+import io.micrometer.core.instrument.MeterRegistry;
+import io.micrometer.core.instrument.observation.DefaultMeterObservationHandler;
+import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
+import io.micrometer.observation.Observation;
+import io.micrometer.observation.ObservationHandler;
+import io.micrometer.observation.ObservationRegistry;
+import io.micrometer.tracing.Span;
+import io.micrometer.tracing.TraceContext;
+import io.micrometer.tracing.Tracer;
+import io.micrometer.tracing.handler.DefaultTracingObservationHandler;
+import io.micrometer.tracing.handler.PropagatingReceiverTracingObservationHandler;
+import io.micrometer.tracing.handler.PropagatingSenderTracingObservationHandler;
+import io.micrometer.tracing.propagation.Propagator;
+import io.micrometer.tracing.test.simple.SimpleTracer;
+import org.apache.kafka.clients.consumer.ConsumerRecord;
+import org.jspecify.annotations.Nullable;
+import org.junit.jupiter.api.Test;
+
+import org.springframework.beans.factory.annotation.Autowired;
+import org.springframework.context.annotation.Bean;
+import org.springframework.context.annotation.Configuration;
+import org.springframework.kafka.annotation.EnableKafka;
+import org.springframework.kafka.annotation.KafkaListener;
+import org.springframework.kafka.config.ConcurrentKafkaListenerContainerFactory;
+import org.springframework.kafka.core.ConsumerFactory;
+import org.springframework.kafka.core.DefaultKafkaConsumerFactory;
+import org.springframework.kafka.core.DefaultKafkaProducerFactory;
+import org.springframework.kafka.core.KafkaTemplate;
+import org.springframework.kafka.core.ProducerFactory;
+import org.springframework.kafka.test.EmbeddedKafkaBroker;
+import org.springframework.kafka.test.context.EmbeddedKafka;
+import org.springframework.kafka.test.utils.KafkaTestUtils;
+import org.springframework.test.annotation.DirtiesContext;
+import org.springframework.test.context.junit.jupiter.SpringJUnitConfig;
+
+import static org.assertj.core.api.Assertions.assertThat;
+
+/**
+ * Tests for batch individual record observation functionality.
+ *
+ * @author Igor Quintanilha
+ * @since 3.4
+ */
+@SpringJUnitConfig
+@EmbeddedKafka(topics = {BatchIndividualRecordObservationTests.BATCH_INDIVIDUAL_OBSERVATION_TOPIC,
+		BatchIndividualRecordObservationTests.BATCH_ONLY_OBSERVATION_TOPIC}, partitions = 1)
+@DirtiesContext
+public class BatchIndividualRecordObservationTests {
+
+	public static final String BATCH_INDIVIDUAL_OBSERVATION_TOPIC = "batch.individual.observation";
+
+	public static final String BATCH_ONLY_OBSERVATION_TOPIC = "batch.only.observation";
+
+	@Test
+	void batchIndividualRecordObservationCreatesObservationPerRecord(@Autowired BatchListener listener,
+																		@Autowired KafkaTemplate<Integer, String> template, @Autowired TestObservationHandler observationHandler,
+																		@Autowired SimpleTracer tracer)
+			throws InterruptedException {
+
+		// Clear any existing observations and spans
+		observationHandler.clear();
+		tracer.getSpans().clear();
+
+		// Send multiple messages
+		template.send(BATCH_INDIVIDUAL_OBSERVATION_TOPIC, "message-1");
+		template.send(BATCH_INDIVIDUAL_OBSERVATION_TOPIC, "message-2");
+		template.send(BATCH_INDIVIDUAL_OBSERVATION_TOPIC, "message-3");
+
+		// Wait for batch processing
+		assertThat(listener.latch.await(10, TimeUnit.SECONDS)).isTrue();
+
+		// With batch individual record observation enabled, we should get observations for individual records
+		assertThat(observationHandler.getStartedObservations())
+				.as("Should create observations when batch individual record observation is enabled")
+				.isEqualTo(3);
+
+		// Verify that producer and consumer observations are created
+		var spans = new ArrayList<>(tracer.getSpans());
+		var producerSpans = spans.stream()
+				.filter(span -> "PRODUCER".equals(span.getKind().name()))
+				.toList();
+		var consumerSpans = spans.stream()
+				.filter(span -> "CONSUMER".equals(span.getKind().name()))
+				.toList();
+
+		assertThat(producerSpans)
+				.as("Should have 3 producer spans")
+				.hasSize(3);
+
+		assertThat(consumerSpans)
+				.as("Should have 3 consumer spans for individual records")
+				.hasSize(3);
+
+		// Verify propagation worked - each consumer span should have the propagated values
+		// And verify that consumer spans are in the correct order
+		assertThat(consumerSpans)
+				.as("Should have exactly 3 consumer spans")
+				.hasSize(3);
+
+		// Verify first consumer span has msg-1
+		assertThat(consumerSpans.get(0).getTags())
+				.as("First consumer span should have propagated values from first producer")
+				.containsEntry("foo", "some foo value")
+				.containsEntry("bar", "some bar value")
+				.containsEntry("message-id", "msg-1");
+
+		// Verify second consumer span has msg-2
+		assertThat(consumerSpans.get(1).getTags())
+				.as("Second consumer span should have propagated values from second producer")
+				.containsEntry("foo", "some foo value")
+				.containsEntry("bar", "some bar value")
+				.containsEntry("message-id", "msg-2");
+
+		// Verify third consumer span has msg-3
+		assertThat(consumerSpans.get(2).getTags())
+				.as("Third consumer span should have propagated values from third producer")
+				.containsEntry("foo", "some foo value")
+				.containsEntry("bar", "some bar value")
+				.containsEntry("message-id", "msg-3");
+
+		assertThat(listener.processedRecords).hasSize(3);
+	}
+
+	@Test
+	void batchIndividualRecordObservationDisabledCreatesNoIndividualObservations(@Autowired BatchListenerWithoutIndividualObservation batchListener,
+																					@Autowired KafkaTemplate<Integer, String> template, @Autowired TestObservationHandler observationHandler)
+			throws InterruptedException {
+
+		// Clear any existing observations
+		observationHandler.clear();
+
+		// Send messages
+		template.send(BATCH_ONLY_OBSERVATION_TOPIC, "batch-message-1");
+		template.send(BATCH_ONLY_OBSERVATION_TOPIC, "batch-message-2");
+
+		// Wait for batch processing
+		assertThat(batchListener.latch.await(10, TimeUnit.SECONDS)).isTrue();
+
+		// When individual record observation is disabled, no individual observations should be created
+		assertThat(observationHandler.getStartedObservations())
+				.as("No individual observations should be created when batch individual observation is disabled")
+				.isZero();
+
+		assertThat(batchListener.processedRecords).hasSize(2);
+	}
+
+	@Configuration
+	@EnableKafka
+	static class Config {
+
+		@Bean
+		ProducerFactory<Integer, String> producerFactory(EmbeddedKafkaBroker broker) {
+			return new DefaultKafkaProducerFactory<>(
+					KafkaTestUtils.producerProps(broker));
+		}
+
+		@Bean
+		ConsumerFactory<Integer, String> consumerFactory(EmbeddedKafkaBroker broker) {
+			return new DefaultKafkaConsumerFactory<>(
+					KafkaTestUtils.consumerProps(broker, "batch-tests", false));
+		}
+
+		@Bean
+		KafkaTemplate<Integer, String> template(ProducerFactory<Integer, String> pf, ObservationRegistry observationRegistry) {
+			KafkaTemplate<Integer, String> template = new KafkaTemplate<>(pf);
+			template.setObservationEnabled(true);
+			template.setObservationRegistry(observationRegistry);
+			return template;
+		}
+
+		@Bean
+		ConcurrentKafkaListenerContainerFactory<Integer, String> kafkaListenerContainerFactory(
+				ConsumerFactory<Integer, String> cf) {
+			ConcurrentKafkaListenerContainerFactory<Integer, String> factory =
+					new ConcurrentKafkaListenerContainerFactory<>();
+			factory.setConsumerFactory(cf);
+			factory.setBatchListener(true);
+			factory.getContainerProperties().setMicrometerEnabled(true);
+			factory.getContainerProperties().setObservationEnabled(false);
+			return factory;
+		}
+
+		@Bean
+		ConcurrentKafkaListenerContainerFactory<Integer, String> observationListenerContainerFactory(
+				ConsumerFactory<Integer, String> cf, ObservationRegistry observationRegistry) {
+			ConcurrentKafkaListenerContainerFactory<Integer, String> factory =
+					new ConcurrentKafkaListenerContainerFactory<>();
+			factory.setConsumerFactory(cf);
+			factory.setBatchListener(true);
+			factory.getContainerProperties().setObservationEnabled(true);
+			factory.getContainerProperties().setObservationRegistry(observationRegistry);
+			factory.getContainerProperties().setRecordObservationsInBatch(true);
+			return factory;
+		}
+
+		@Bean
+		ConcurrentKafkaListenerContainerFactory<Integer, String> batchOnlyObservationListenerContainerFactory(
+				ConsumerFactory<Integer, String> cf, ObservationRegistry observationRegistry) {
+			ConcurrentKafkaListenerContainerFactory<Integer, String> factory =
+					new ConcurrentKafkaListenerContainerFactory<>();
+			factory.setConsumerFactory(cf);
+			factory.setBatchListener(true);
+			factory.getContainerProperties().setObservationEnabled(true);
+			factory.getContainerProperties().setObservationRegistry(observationRegistry);
+			factory.getContainerProperties().setRecordObservationsInBatch(false);
+			return factory;
+		}
+
+		@Bean
+		TestObservationHandler testObservationHandler() {
+			return new TestObservationHandler();
+		}
+
+		@Bean
+		MeterRegistry meterRegistry() {
+			return new SimpleMeterRegistry();
+		}
+
+		@Bean
+		SimpleTracer simpleTracer() {
+			return new SimpleTracer();
+		}
+
+		@Bean
+		Propagator propagator(Tracer tracer) {
+			return new Propagator() {
+
+				private final AtomicInteger messageCounter = new AtomicInteger(0);
+
+				// List of headers required for tracing propagation
+				@Override
+				public List<String> fields() {
+					return Arrays.asList("foo", "bar", "message-id");
+				}
+
+				// This is called on the producer side when the message is being sent
+				@Override
+				public <C> void inject(TraceContext context, @Nullable C carrier, Setter<C> setter) {
+					setter.set(carrier, "foo", "some foo value");
+					setter.set(carrier, "bar", "some bar value");
+					// Add unique message identifier
+					String messageId = "msg-" + messageCounter.incrementAndGet();
+					setter.set(carrier, "message-id", messageId);
+				}
+
+				// This is called on the consumer side when the message is consumed
+				@Override
+				public <C> Span.Builder extract(C carrier, Getter<C> getter) {
+					String foo = getter.get(carrier, "foo");
+					String bar = getter.get(carrier, "bar");
+					String messageId = getter.get(carrier, "message-id");
+					return tracer.spanBuilder()
+							.tag("foo", foo)
+							.tag("bar", bar)
+							.tag("message-id", messageId);
+				}
+			};
+		}
+
+		@Bean
+		ObservationRegistry observationRegistry(Tracer tracer, Propagator propagator, MeterRegistry meterRegistry, TestObservationHandler testObservationHandler) {
+			ObservationRegistry observationRegistry = ObservationRegistry.create();
+			observationRegistry.observationConfig()
+					.observationHandler(
+							// Composite will pick the first matching handler
+							new ObservationHandler.FirstMatchingCompositeObservationHandler(
+									// This is responsible for creating a child span on the sender side
+									new PropagatingSenderTracingObservationHandler<>(tracer, propagator),
+									// This is responsible for creating a span on the receiver side
+									new PropagatingReceiverTracingObservationHandler<>(tracer, propagator),
+									// This is responsible for creating a default span
+									new DefaultTracingObservationHandler(tracer)))
+					.observationHandler(new DefaultMeterObservationHandler(meterRegistry))
+					.observationHandler(testObservationHandler);
+			return observationRegistry;
+		}
+
+		@Bean
+		BatchListener batchListener() {
+			return new BatchListener();
+		}
+
+		@Bean
+		BatchListenerWithoutIndividualObservation batchListenerWithoutIndividualObservation() {
+			return new BatchListenerWithoutIndividualObservation();
+		}
+	}
+
+	static class BatchListener {
+		final CountDownLatch latch = new CountDownLatch(1);
+
+		final List<String> processedRecords = new ArrayList<>();
+
+		@KafkaListener(topics = BATCH_INDIVIDUAL_OBSERVATION_TOPIC, containerFactory = "observationListenerContainerFactory")
+		public void listen(List<ConsumerRecord<Integer, String>> records) {
+			for (ConsumerRecord<Integer, String> record : records) {
+				processedRecords.add(record.value());
+			}
+			latch.countDown();
+		}
+	}
+
+	static class BatchListenerWithoutIndividualObservation {
+		final CountDownLatch latch = new CountDownLatch(1);
+
+		final List<String> processedRecords = new ArrayList<>();
+
+		@KafkaListener(topics = BATCH_ONLY_OBSERVATION_TOPIC, containerFactory = "batchOnlyObservationListenerContainerFactory")
+		public void listen(List<ConsumerRecord<Integer, String>> records) {
+			for (ConsumerRecord<Integer, String> record : records) {
+				processedRecords.add(record.value());
+			}
+			latch.countDown();
+		}
+	}
+
+	static class TestObservationHandler implements ObservationHandler<Observation.Context> {
+
+		private final AtomicInteger startedObservations = new AtomicInteger(0);
+
+		@Override
+		public void onStart(Observation.Context context) {
+			if (!(context instanceof KafkaRecordReceiverContext)) {
+				return; // Ignore if not a valid observation context
+			}
+			startedObservations.incrementAndGet();
+		}
+
+		@Override
+		public void onStop(Observation.Context context) {
+			// No-op for this test
+		}
+
+		@Override
+		public void onError(Observation.Context context) {
+			// No-op for this test
+		}
+
+		@Override
+		public boolean supportsContext(Observation.Context context) {
+			return true;
+		}
+
+		public int getStartedObservations() {
+			return startedObservations.get();
+		}
+
+		public void clear() {
+			startedObservations.set(0);
+		}
+	}
+
+}
---FILE---
@@ -20,7 +20,6 @@
 import java.util.Map;
 import java.util.concurrent.CountDownLatch;
 import java.util.concurrent.TimeUnit;
-import java.util.stream.Collectors;
 
 import io.micrometer.common.KeyValues;
 import io.micrometer.core.tck.MeterRegistryAssert;
@@ -79,10 +78,10 @@ public SampleTestRunnerConsumer yourCode() {
 					.hasSize(4);
 			List<FinishedSpan> producerSpans = finishedSpans.stream()
 					.filter(span -> span.getKind().equals(Kind.PRODUCER))
-					.collect(Collectors.toList());
+					.toList();
 			List<FinishedSpan> consumerSpans = finishedSpans.stream()
 					.filter(span -> span.getKind().equals(Kind.CONSUMER))
-					.collect(Collectors.toList());
+					.toList();
 			SpanAssert.assertThat(producerSpans.get(0))
 					.hasTag("spring.kafka.template.name", "template");
 			assertThat(producerSpans.get(0).getRemoteServiceName())
---FILE---
@@ -17,7 +17,7 @@ buildscript {
 plugins {
 	id 'base'
 	id 'idea'
-	id 'org.ajoberstar.grgit' version '5.3.0'
+	id 'org.ajoberstar.grgit' version '5.3.2'
 	id 'io.spring.nohttp' version '0.0.11'
 	id 'io.spring.dependency-management' version '1.1.7' apply false
 	id 'io.freefair.aggregate-javadoc' version '8.11'
@@ -55,16 +55,16 @@ ext {
 	awaitilityVersion = '4.3.0'
 	hamcrestVersion = '3.0'
 	hibernateValidationVersion = '8.0.2.Final'
-	jacksonBomVersion = '2.19.0'
+	jacksonBomVersion = '2.19.1'
 	jaywayJsonPathVersion = '2.9.0'
 	junit4Version = '4.13.2'
 	junitJupiterVersion = '5.13.1'
 	kafkaVersion = '4.0.0'
 	kotlinCoroutinesVersion = '1.10.2'
 	log4jVersion = '2.24.3'
 	micrometerDocsVersion = '1.0.4'
-	micrometerVersion = '1.15.0'
-	micrometerTracingVersion = '1.5.0'
+	micrometerVersion = '1.15.1'
+	micrometerTracingVersion = '1.5.1'
 	mockitoVersion = '5.18.0'
 	reactorVersion = '2025.0.0-SNAPSHOT'
 	scalaVersion = '2.13'
---FILE---
@@ -22,6 +22,35 @@ IMPORTANT: If the interceptor mutates the record (by creating a new one), the `t
 
 The `CompositeRecordInterceptor` and `CompositeBatchInterceptor` can be used to invoke multiple interceptors.
 
+Starting with version 4.0, `AbstractMessageListenerContainer` exposes `getRecordInterceptor()` as a public method.
+If the returned interceptor is an instance of `CompositeRecordInterceptor`, additional `RecordInterceptor` instances can be added to it even after the container instance extending `AbstractMessageListenerContainer` has been created and a `RecordInterceptor` has already been configured.
+The following example shows how to do so:
+
+[source, java]
+----
+public void configureRecordInterceptor(KafkaMessageListenerContainer<Integer, String> container) {
+    CompositeRecordInterceptor compositeInterceptor;
+
+    RecordInterceptor<Integer, String> previousInterceptor = container.getRecordInterceptor();
+    if (previousInterceptor instanceof CompositeRecordInterceptor interceptor) {
+        compositeInterceptor = interceptor;
+    } else {
+        compositeInterceptor = new CompositeRecordInterceptor<>();
+        container.setRecordInterceptor(compositeInterceptor);
+    }
+
+    if (previousInterceptor != null) {
+        compositeRecordInterceptor.addRecordInterceptor(previousInterceptor);
+    }
+
+    RecordInterceptor<Integer, String> recordInterceptor1 = new RecordInterceptor() {...};
+    RecordInterceptor<Integer, String> recordInterceptor2 = new RecordInterceptor() {...};
+
+    compositeInterceptor.addRecordInterceptor(recordInterceptor1);
+    compositeInterceptor.addRecordInterceptor(recordInterceptor2);
+}
+----
+
 By default, starting with version 2.8, when using transactions, the interceptor is invoked before the transaction has started.
 You can set the listener container's `interceptBeforeTx` property to `false` to invoke the interceptor after the transaction has started instead.
 Starting with version 2.9, this will apply to any transaction manager, not just `KafkaAwareTransactionManager`+++s+++.
@@ -265,4 +294,3 @@ The listener containers implement `SmartLifecycle`, and `autoStartup` is `true`
 The containers are started in a late phase (`Integer.MAX-VALUE - 100`).
 Other components that implement `SmartLifecycle`, to handle data from listeners, should be started in an earlier phase.
 The `- 100` leaves room for later phases to enable components to be auto-started after the containers.
-
---FILE---
@@ -77,8 +77,14 @@ For details, see xref:kafka/receiving-messages/rebalance-listeners.adoc#new-reba
 The `DefaultKafkaHeaderMapper` and `SimpleKafkaHeaderMapper` support multi-value header mapping for Kafka records.
 More details are available in xref:kafka/headers.adoc#multi-value-header[Support multi-value header mapping].
 
+[[x40-add-record-interceptor]]
+=== Configure additional `RecordInterceptor`
+
+Listener containers now support interceptor customization via `getRecordInterceptor()`.
+See the xref:kafka/receiving-messages/message-listener-container.adoc#message-listener-container[Message Listener Containers] section for details.
+
 [[x40-batch-observability]]
 === Per-Record Observation in Batch Listeners
 
 It is now possible to get an observation for each record when using a batch listener.
-See xref:kafka/micrometer.adoc#batch-listener-obs[Observability for Batch Listeners] for more information.
+See xref:kafka/micrometer.adoc#batch-listener-obs[Observability for Batch Listeners] for more information.
\ No newline at end of file
---FILE---
@@ -460,7 +460,12 @@ public void setKafkaAdmin(KafkaAdmin kafkaAdmin) {
 		this.kafkaAdmin = kafkaAdmin;
 	}
 
-	protected @Nullable RecordInterceptor<K, V> getRecordInterceptor() {
+	/**
+	 * Get the {@link RecordInterceptor} for modification, if configured.
+	 * @return the {@link RecordInterceptor}, or {@code null} if not configured
+	 * @since 4.0
+	 */
+	public @Nullable RecordInterceptor<K, V> getRecordInterceptor() {
 		return this.recordInterceptor;
 	}
 
---FILE---
@@ -35,6 +35,7 @@
  *
  * @author Artem Bilan
  * @author Gary Russell
+ * @author Sanghyeok An
  * @since 2.3
  *
  */
@@ -92,4 +93,13 @@ public void afterRecord(ConsumerRecord<K, V> record, Consumer<K, V> consumer) {
 		this.delegates.forEach(del -> del.afterRecord(record, consumer));
 	}
 
+	/**
+	 * Add an {@link RecordInterceptor} to delegates.
+	 * @param recordInterceptor the interceptor.
+	 * @since 4.0
+	 */
+	public void addRecordInterceptor(RecordInterceptor<K, V> recordInterceptor) {
+		this.delegates.add(recordInterceptor);
+	}
+
 }
---FILE---
@@ -1498,7 +1498,7 @@ protected void handleAsyncFailure() {
 			// We will give up on retrying with the remaining copied and failed Records.
 			for (FailedRecordTuple<K, V> copyFailedRecord : copyFailedRecords) {
 				try {
-					invokeErrorHandlerBySingleRecord(copyFailedRecord);
+					copyFailedRecord.observation.scoped(() -> invokeErrorHandlerBySingleRecord(copyFailedRecord));
 				}
 				catch (Exception e) {
 					this.logger.warn(() ->
@@ -2423,21 +2423,6 @@ private void ackBatch(final ConsumerRecords<K, V> records) throws InterruptedExc
 			}
 		}
 
-		private void invokeBatchWithIndividualRecordObservation(List<ConsumerRecord<K, V>> recordList) {
-			// Create individual observations for each record without scopes
-			for (ConsumerRecord<K, V> record : recordList) {
-				Observation observation = KafkaListenerObservation.LISTENER_OBSERVATION.observation(
-						this.containerProperties.getObservationConvention(),
-							DefaultKafkaListenerObservationConvention.INSTANCE,
-							() -> new KafkaRecordReceiverContext(record, getListenerId(), getClientId(), this.consumerGroupId,
-									this::clusterId),
-							this.observationRegistry);
-				observation.observe(() -> {
-					this.logger.debug(() -> "Observing record in batch: " + KafkaUtils.format(record));
-				});
-			}
-		}
-
 		private void invokeBatchOnMessageWithRecordsOrList(final ConsumerRecords<K, V> recordsArg,
 				List<ConsumerRecord<K, V>> recordListArg) {
 
@@ -2486,6 +2471,21 @@ private void invokeBatchOnMessageWithRecordsOrList(final ConsumerRecords<K, V> r
 			}
 		}
 
+		private void invokeBatchWithIndividualRecordObservation(List<ConsumerRecord<K, V>> recordList) {
+			// Create individual observations for each record without scopes
+			for (ConsumerRecord<K, V> record : recordList) {
+				Observation observation = KafkaListenerObservation.LISTENER_OBSERVATION.observation(
+						this.containerProperties.getObservationConvention(),
+						DefaultKafkaListenerObservationConvention.INSTANCE,
+						() -> new KafkaRecordReceiverContext(record, getListenerId(), getClientId(), this.consumerGroupId,
+								this::clusterId),
+						this.observationRegistry);
+				observation.observe(() -> {
+					this.logger.debug(() -> "Observing record in batch: " + KafkaUtils.format(record));
+				});
+			}
+		}
+
 		private void doInvokeBatchOnMessage(final ConsumerRecords<K, V> records,
 				List<ConsumerRecord<K, V>> recordList) {
 
@@ -3453,8 +3453,13 @@ private Collection<ConsumerRecord<K, V>> getHighestOffsetRecords(ConsumerRecords
 					.values();
 		}
 
+		private Observation getCurrentObservation() {
+			Observation currentObservation = this.observationRegistry.getCurrentObservation();
+			return currentObservation == null ? Observation.NOOP : currentObservation;
+		}
+
 		private void callbackForAsyncFailure(ConsumerRecord<K, V> cRecord, RuntimeException ex) {
-			this.failedRecords.addLast(new FailedRecordTuple<>(cRecord, ex));
+			this.failedRecords.addLast(new FailedRecordTuple<>(cRecord, ex, getCurrentObservation()));
 		}
 
 		@Override
@@ -4071,6 +4076,6 @@ private static class StopAfterFenceException extends KafkaException {
 
 	}
 
-	private record FailedRecordTuple<K, V>(ConsumerRecord<K, V> record, RuntimeException ex) { }
+	private record FailedRecordTuple<K, V>(ConsumerRecord<K, V> record, RuntimeException ex, Observation observation) { }
 
 }
---FILE---
@@ -549,7 +549,7 @@ else if (!(result instanceof CompletableFuture<?>)) {
 		}
 
 		completableFutureResult.whenComplete((r, t) -> {
-			try {
+			try (var scope = observation.openScope()) {
 				if (t == null) {
 					asyncSuccess(r, replyTopic, source, messageReturnType);
 					if (isAsyncReplies()) {
@@ -736,13 +736,15 @@ protected void asyncFailure(Object request, @Nullable Acknowledgment acknowledgm
 									"Async Fail", Objects.requireNonNull(source).getPayload()), cause));
 		}
 		catch (Throwable ex) {
-			this.logger.error(t, () -> "Future, Mono, or suspend function was completed with an exception for " + source);
 			acknowledge(acknowledgment);
 			if (canAsyncRetry(request, ex) && this.asyncRetryCallback != null) {
 				@SuppressWarnings("unchecked")
 				ConsumerRecord<K, V> record = (ConsumerRecord<K, V>) request;
 				this.asyncRetryCallback.accept(record, (RuntimeException) ex);
 			}
+			else {
+				this.logger.error(ex, () -> "Future, Mono, or suspend function was completed with an exception for " + source);
+			}
 		}
 	}
 
---FILE---
@@ -16,9 +16,10 @@
 
 package org.springframework.kafka.support.serializer;
 
-import java.util.LinkedHashMap;
+import java.util.Comparator;
 import java.util.Map;
 import java.util.Map.Entry;
+import java.util.TreeMap;
 
 import org.apache.kafka.common.errors.SerializationException;
 import org.apache.kafka.common.header.Headers;
@@ -32,13 +33,29 @@
  * @author Gary Russell
  * @author Artem Bilan
  * @author Wang Zhiyang
+ * @author Mahesh Aravind V
  *
  * @since 2.7.9
  *
  */
 public class DelegatingByTypeSerializer implements Serializer<Object> {
 
-	private final Map<Class<?>, Serializer<?>> delegates = new LinkedHashMap<>();
+	private static final Comparator<Class<?>> DELEGATES_ASSIGNABILITY_COMPARATOR =
+			(class1, class2) -> {
+
+				if (class1 == class2) {
+					return 0; // Classes are the same
+				}
+				if (class1.isAssignableFrom(class2)) {
+					return 1; // class2 is a superclass or superinterface of class1, so class2 should come first
+				}
+				if (class2.isAssignableFrom(class1)) {
+					return -1; // class1 is a superclass or superinterface of class2, so class1 should come first
+				}
+				return class1.getName().compareTo(class2.getName()); // If no inheritance relation, compare by name
+			};
+
+	private final Map<Class<?>, Serializer<?>> delegates = new TreeMap<>(DELEGATES_ASSIGNABILITY_COMPARATOR);
 
 	private final boolean assignable;
 
@@ -51,17 +68,21 @@ public DelegatingByTypeSerializer(Map<Class<?>, Serializer<?>> delegates) {
 	}
 
 	/**
-	 * Construct an instance with the map of delegates; keys matched exactly or if the
-	 * target object is assignable to the key, depending on the assignable argument.
-	 * If assignable, entries are checked in the natural entry order so an ordered map
-	 * such as a {@link LinkedHashMap} is recommended.
-	 * @param delegates the delegates.
-	 * @param assignable whether the target is assignable to the key.
+	 * Construct an instance with the map of delegates.
+	 * If {@code assignable} is {@code false}, only exact key matches are considered.
+	 * If {@code assignable} is {@code true}, a delegate is selected if its key class
+	 * is assignable from the target object's class. When multiple matches are possible,
+	 * the most specific matching class is selected — that is, the closest match in the
+	 * class hierarchy.
+	 * @param delegates the delegates
+	 * @param assignable true if {@link #findDelegate(Object, Map)} should consider assignability to
+	 * the key rather than an exact match.
 	 * @since 2.8.3
 	 */
 	public DelegatingByTypeSerializer(Map<Class<?>, Serializer<?>> delegates, boolean assignable) {
 		Assert.notNull(delegates, "'delegates' cannot be null");
 		Assert.noNullElements(delegates.values(), "Serializers in delegates map cannot be null");
+
 		this.delegates.putAll(delegates);
 		this.assignable = assignable;
 	}
@@ -101,7 +122,7 @@ public byte[] serialize(String topic, Headers headers, Object data) {
 		return delegate.serialize(topic, headers, data);
 	}
 
-	private  <T> Serializer<T> findDelegate(T data) {
+	protected  <T> Serializer<T> findDelegate(T data) {
 		return findDelegate(data, this.delegates);
 	}
 
---FILE---
@@ -3842,7 +3842,7 @@ public void onMessage(ConsumerRecord<Integer, String> data) {
 		containerProps.setClientId("clientId");
 
 		CountDownLatch afterLatch = new CountDownLatch(1);
-		RecordInterceptor<Integer, String> recordInterceptor = spy(new RecordInterceptor<Integer, String>() {
+		RecordInterceptor<Integer, String> recordInterceptor1 = spy(new RecordInterceptor<Integer, String>() {
 
 			@Override
 			public @NonNull ConsumerRecord<Integer, String> intercept(ConsumerRecord<Integer, String> record,
@@ -3858,25 +3858,54 @@ public void clearThreadState(Consumer<?, ?> consumer) {
 
 		});
 
+		RecordInterceptor<Integer, String> recordInterceptor2 = spy(new RecordInterceptor<Integer, String>() {
+
+			@Override
+			public @NonNull ConsumerRecord<Integer, String> intercept(ConsumerRecord<Integer, String> record,
+																	Consumer<Integer, String> consumer) {
+
+				return record;
+			}
+
+			@Override
+			public void clearThreadState(Consumer<?, ?> consumer) {
+				afterLatch.countDown();
+			}
+
+		});
+
 		KafkaMessageListenerContainer<Integer, String> container =
 				new KafkaMessageListenerContainer<>(cf, containerProps);
-		container.setRecordInterceptor(recordInterceptor);
+		container.setRecordInterceptor(new CompositeRecordInterceptor<>());
+		if (container.getRecordInterceptor() instanceof CompositeRecordInterceptor<Integer, String> composite) {
+			composite.addRecordInterceptor(recordInterceptor1);
+			composite.addRecordInterceptor(recordInterceptor2);
+		}
+
 		container.start();
 		assertThat(latch.await(10, TimeUnit.SECONDS)).isTrue();
 		assertThat(afterLatch.await(10, TimeUnit.SECONDS)).isTrue();
 
-		InOrder inOrder = inOrder(recordInterceptor, messageListener, consumer);
-		inOrder.verify(recordInterceptor).setupThreadState(eq(consumer));
+		InOrder inOrder = inOrder(recordInterceptor1, recordInterceptor2, messageListener, consumer);
+		inOrder.verify(recordInterceptor1).setupThreadState(eq(consumer));
+		inOrder.verify(recordInterceptor2).setupThreadState(eq(consumer));
 		inOrder.verify(consumer).poll(Duration.ofMillis(ContainerProperties.DEFAULT_POLL_TIMEOUT));
-		inOrder.verify(recordInterceptor).intercept(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).intercept(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).intercept(eq(firstRecord), eq(consumer));
 		inOrder.verify(messageListener).onMessage(eq(firstRecord));
-		inOrder.verify(recordInterceptor).success(eq(firstRecord), eq(consumer));
-		inOrder.verify(recordInterceptor).afterRecord(eq(firstRecord), eq(consumer));
-		inOrder.verify(recordInterceptor).intercept(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).success(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).success(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).afterRecord(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).afterRecord(eq(firstRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).intercept(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).intercept(eq(secondRecord), eq(consumer));
 		inOrder.verify(messageListener).onMessage(eq(secondRecord));
-		inOrder.verify(recordInterceptor).success(eq(secondRecord), eq(consumer));
-		inOrder.verify(recordInterceptor).afterRecord(eq(secondRecord), eq(consumer));
-		inOrder.verify(recordInterceptor).clearThreadState(eq(consumer));
+		inOrder.verify(recordInterceptor1).success(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).success(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).afterRecord(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor2).afterRecord(eq(secondRecord), eq(consumer));
+		inOrder.verify(recordInterceptor1).clearThreadState(eq(consumer));
+		inOrder.verify(recordInterceptor2).clearThreadState(eq(consumer));
 		container.stop();
 	}
 
---FILE---
@@ -64,7 +64,7 @@
  * Tests for batch individual record observation functionality.
  *
  * @author Igor Quintanilha
- * @since 3.4
+ * @since 4.0
  */
 @SpringJUnitConfig
 @EmbeddedKafka(topics = {BatchIndividualRecordObservationTests.BATCH_INDIVIDUAL_OBSERVATION_TOPIC,
---FILE---
@@ -38,15 +38,16 @@
 import io.micrometer.observation.Observation;
 import io.micrometer.observation.ObservationHandler;
 import io.micrometer.observation.ObservationRegistry;
-import io.micrometer.observation.tck.TestObservationRegistry;
 import io.micrometer.tracing.Span;
 import io.micrometer.tracing.TraceContext;
 import io.micrometer.tracing.Tracer;
 import io.micrometer.tracing.handler.DefaultTracingObservationHandler;
 import io.micrometer.tracing.handler.PropagatingReceiverTracingObservationHandler;
 import io.micrometer.tracing.handler.PropagatingSenderTracingObservationHandler;
+import io.micrometer.tracing.handler.TracingAwareMeterObservationHandler;
 import io.micrometer.tracing.propagation.Propagator;
 import io.micrometer.tracing.test.simple.SimpleSpan;
+import io.micrometer.tracing.test.simple.SimpleTraceContext;
 import io.micrometer.tracing.test.simple.SimpleTracer;
 import org.apache.kafka.clients.admin.AdminClientConfig;
 import org.apache.kafka.clients.consumer.Consumer;
@@ -70,8 +71,10 @@
 import org.springframework.context.annotation.Configuration;
 import org.springframework.context.annotation.Primary;
 import org.springframework.kafka.KafkaException;
+import org.springframework.kafka.annotation.DltHandler;
 import org.springframework.kafka.annotation.EnableKafka;
 import org.springframework.kafka.annotation.KafkaListener;
+import org.springframework.kafka.annotation.RetryableTopic;
 import org.springframework.kafka.config.ConcurrentKafkaListenerContainerFactory;
 import org.springframework.kafka.config.KafkaListenerEndpointRegistry;
 import org.springframework.kafka.core.ConsumerFactory;
@@ -80,6 +83,7 @@
 import org.springframework.kafka.core.KafkaAdmin;
 import org.springframework.kafka.core.KafkaTemplate;
 import org.springframework.kafka.core.ProducerFactory;
+import org.springframework.kafka.listener.ContainerProperties;
 import org.springframework.kafka.listener.MessageListenerContainer;
 import org.springframework.kafka.listener.RecordInterceptor;
 import org.springframework.kafka.requestreply.ReplyingKafkaTemplate;
@@ -90,6 +94,9 @@
 import org.springframework.kafka.test.context.EmbeddedKafka;
 import org.springframework.kafka.test.utils.KafkaTestUtils;
 import org.springframework.messaging.handler.annotation.SendTo;
+import org.springframework.retry.annotation.Backoff;
+import org.springframework.scheduling.TaskScheduler;
+import org.springframework.scheduling.concurrent.ThreadPoolTaskScheduler;
 import org.springframework.test.annotation.DirtiesContext;
 import org.springframework.test.context.junit.jupiter.SpringJUnitConfig;
 import org.springframework.util.StringUtils;
@@ -113,7 +120,8 @@
 @EmbeddedKafka(topics = {ObservationTests.OBSERVATION_TEST_1, ObservationTests.OBSERVATION_TEST_2,
 		ObservationTests.OBSERVATION_TEST_3, ObservationTests.OBSERVATION_TEST_4, ObservationTests.OBSERVATION_REPLY,
 		ObservationTests.OBSERVATION_RUNTIME_EXCEPTION, ObservationTests.OBSERVATION_ERROR,
-		ObservationTests.OBSERVATION_TRACEPARENT_DUPLICATE}, partitions = 1)
+		ObservationTests.OBSERVATION_TRACEPARENT_DUPLICATE, ObservationTests.OBSERVATION_ASYNC_FAILURE_TEST,
+		ObservationTests.OBSERVATION_ASYNC_FAILURE_WITH_RETRY_TEST}, partitions = 1)
 @DirtiesContext
 public class ObservationTests {
 
@@ -137,6 +145,55 @@ public class ObservationTests {
 
 	public final static String OBSERVATION_TRACEPARENT_DUPLICATE = "observation.traceparent.duplicate";
 
+	public final static String OBSERVATION_ASYNC_FAILURE_TEST = "observation.async.failure.test";
+
+	public final static String OBSERVATION_ASYNC_FAILURE_WITH_RETRY_TEST = "observation.async.failure.retry.test";
+
+	@Test
+	void asyncRetryScopePropagation(@Autowired AsyncFailureListener asyncFailureListener,
+			@Autowired KafkaTemplate<Integer, String> template,
+			@Autowired SimpleTracer tracer,
+			@Autowired ObservationRegistry observationRegistry) throws InterruptedException {
+
+		// Clear any previous spans
+		tracer.getSpans().clear();
+
+		// Create an observation scope to ensure we have a proper trace context
+		var testObservation = Observation.createNotStarted("test.message.send", observationRegistry);
+
+		// Send a message within the observation scope to ensure trace context is propagated
+		testObservation.observe(() -> {
+			try {
+				template.send(OBSERVATION_ASYNC_FAILURE_TEST, "trigger-async-failure").get(5, TimeUnit.SECONDS);
+			}
+			catch (Exception e) {
+				throw new RuntimeException("Failed to send message", e);
+			}
+		});
+
+		// Wait for the listener to process the message (initial + retry + DLT = 3 invocations)
+		assertThat(asyncFailureListener.asyncFailureLatch.await(100000, TimeUnit.SECONDS)).isTrue();
+
+		// Verify that the captured spans from the listener contexts are all part of the same trace
+		// This demonstrates that the tracing context propagates correctly through the retry mechanism
+		Deque<SimpleSpan> spans = tracer.getSpans();
+		assertThat(spans).hasSizeGreaterThanOrEqualTo(4); // template + listener + retry + DLT spans
+
+		// Verify that spans were captured for each phase and belong to the same trace
+		assertThat(asyncFailureListener.capturedSpanInListener).isNotNull();
+		assertThat(asyncFailureListener.capturedSpanInRetry).isNotNull();
+		assertThat(asyncFailureListener.capturedSpanInDlt).isNotNull();
+
+		// All spans should have the same trace ID, demonstrating trace continuity
+		var originalTraceId = asyncFailureListener.capturedSpanInListener.getTraceId();
+		assertThat(originalTraceId).isNotBlank();
+		assertThat(asyncFailureListener.capturedSpanInRetry.getTraceId()).isEqualTo(originalTraceId);
+		assertThat(asyncFailureListener.capturedSpanInDlt.getTraceId()).isEqualTo(originalTraceId);
+
+		// Clear any previous spans
+		tracer.getSpans().clear();
+	}
+
 	@Test
 	void endToEnd(@Autowired Listener listener, @Autowired KafkaTemplate<Integer, String> template,
 			@Autowired SimpleTracer tracer, @Autowired KafkaListenerEndpointRegistry rler,
@@ -628,6 +685,11 @@ ConcurrentKafkaListenerContainerFactory<Integer, String> kafkaListenerContainerF
 				if (container.getListenerId().equals("obs3")) {
 					container.setKafkaAdmin(this.mockAdmin);
 				}
+				if (container.getListenerId().contains("asyncFailure")) {
+					// Enable async acks to trigger async failure handling
+					container.getContainerProperties().setAsyncAcks(true);
+					container.getContainerProperties().setAckMode(ContainerProperties.AckMode.MANUAL);
+				}
 				if (container.getListenerId().equals("obs4")) {
 					container.setRecordInterceptor(new RecordInterceptor<>() {
 
@@ -662,17 +724,17 @@ MeterRegistry meterRegistry() {
 
 		@Bean
 		ObservationRegistry observationRegistry(Tracer tracer, Propagator propagator, MeterRegistry meterRegistry) {
-			TestObservationRegistry observationRegistry = TestObservationRegistry.create();
+			var observationRegistry = ObservationRegistry.create();
 			observationRegistry.observationConfig().observationHandler(
 							// Composite will pick the first matching handler
 							new ObservationHandler.FirstMatchingCompositeObservationHandler(
-									// This is responsible for creating a child span on the sender side
-									new PropagatingSenderTracingObservationHandler<>(tracer, propagator),
 									// This is responsible for creating a span on the receiver side
 									new PropagatingReceiverTracingObservationHandler<>(tracer, propagator),
+									// This is responsible for creating a child span on the sender side
+									new PropagatingSenderTracingObservationHandler<>(tracer, propagator),
 									// This is responsible for creating a default span
 									new DefaultTracingObservationHandler(tracer)))
-					.observationHandler(new DefaultMeterObservationHandler(meterRegistry));
+					.observationHandler(new TracingAwareMeterObservationHandler<>(new DefaultMeterObservationHandler(meterRegistry), tracer));
 			return observationRegistry;
 		}
 
@@ -683,29 +745,41 @@ Propagator propagator(Tracer tracer) {
 				// List of headers required for tracing propagation
 				@Override
 				public List<String> fields() {
-					return Arrays.asList("foo", "bar");
+					return Arrays.asList("traceId", "spanId", "foo", "bar");
 				}
 
 				// This is called on the producer side when the message is being sent
-				// Normally we would pass information from tracing context - for tests we don't need to
 				@Override
 				public <C> void inject(TraceContext context, @Nullable C carrier, Setter<C> setter) {
 					setter.set(carrier, "foo", "some foo value");
 					setter.set(carrier, "bar", "some bar value");
 
+					setter.set(carrier, "traceId", context.traceId());
+					setter.set(carrier, "spanId", context.spanId());
+
 					// Add a traceparent header to simulate W3C trace context
 					setter.set(carrier, "traceparent", "traceparent-from-propagator");
 				}
 
 				// This is called on the consumer side when the message is consumed
-				// Normally we would use tools like Extractor from tracing but for tests we are just manually creating a span
 				@Override
 				public <C> Span.Builder extract(C carrier, Getter<C> getter) {
 					String foo = getter.get(carrier, "foo");
 					String bar = getter.get(carrier, "bar");
-					return tracer.spanBuilder()
+
+					var traceId = getter.get(carrier, "traceId");
+					var spanId = getter.get(carrier, "spanId");
+
+					Span.Builder spanBuilder = tracer.spanBuilder()
 							.tag("foo", foo)
 							.tag("bar", bar);
+
+					var traceContext = new SimpleTraceContext();
+					traceContext.setTraceId(traceId);
+					traceContext.setSpanId(spanId);
+					spanBuilder = spanBuilder.setParent(traceContext);
+
+					return spanBuilder;
 				}
 			};
 		}
@@ -720,6 +794,15 @@ ExceptionListener exceptionListener() {
 			return new ExceptionListener();
 		}
 
+		@Bean
+		AsyncFailureListener asyncFailureListener(SimpleTracer tracer) {
+			return new AsyncFailureListener(tracer);
+		}
+
+		@Bean
+		public TaskScheduler taskExecutor() {
+			return new ThreadPoolTaskScheduler();
+		}
 	}
 
 	public static class Listener {
@@ -801,4 +884,54 @@ Mono<Void> receive1(ConsumerRecord<Object, Object> record) {
 
 	}
 
+	public static class AsyncFailureListener {
+
+		final CountDownLatch asyncFailureLatch = new CountDownLatch(3);
+
+		volatile @Nullable SimpleSpan capturedSpanInListener;
+
+		volatile @Nullable SimpleSpan capturedSpanInRetry;
+
+		volatile @Nullable SimpleSpan capturedSpanInDlt;
+
+		private final SimpleTracer tracer;
+
+		public AsyncFailureListener(SimpleTracer tracer) {
+			this.tracer = tracer;
+		}
+
+		@RetryableTopic(
+				attempts = "2",
+				backoff = @Backoff(delay = 1000)
+		)
+		@KafkaListener(id = "asyncFailure", topics = OBSERVATION_ASYNC_FAILURE_TEST)
+		CompletableFuture<Void> handleAsync(ConsumerRecord<Integer, String> record) {
+
+			// Use topic name to distinguish between original and retry calls
+			String topicName = record.topic();
+
+			if (topicName.equals(OBSERVATION_ASYNC_FAILURE_TEST)) {
+				// This is the original call
+				this.capturedSpanInListener = this.tracer.currentSpan();
+			}
+			else {
+				// This is a retry call (topic name will be different for retry topics)
+				this.capturedSpanInRetry = this.tracer.currentSpan();
+			}
+
+			this.asyncFailureLatch.countDown();
+
+			// Return a failed CompletableFuture to trigger async failure handling
+			return CompletableFuture.supplyAsync(() -> {
+				throw new RuntimeException("Async failure for observation test");
+			});
+		}
+
+		@DltHandler
+		void handleDlt(ConsumerRecord<Integer, String> record, Exception exception) {
+			this.capturedSpanInDlt = this.tracer.currentSpan();
+			this.asyncFailureLatch.countDown();
+		}
+	}
+
 }
---FILE---
@@ -19,6 +19,7 @@
 import java.nio.ByteBuffer;
 import java.util.Collections;
 import java.util.HashMap;
+import java.util.LinkedHashMap;
 import java.util.Map;
 
 import org.apache.kafka.common.errors.SerializationException;
@@ -41,6 +42,7 @@
 
 import static org.assertj.core.api.Assertions.assertThat;
 import static org.assertj.core.api.Assertions.assertThatExceptionOfType;
+import static org.mockito.Mockito.mock;
 import static org.mockito.Mockito.spy;
 import static org.mockito.Mockito.times;
 import static org.mockito.Mockito.verify;
@@ -122,6 +124,31 @@ void testWithPropertyConfigKeys() {
 		doTestKeys(serializer, deserializer);
 	}
 
+	@Test
+	void shouldOrderDelegatesSoChildComesBeforeParent() {
+		class Parent { }
+
+		class Child extends Parent { }
+
+		Serializer<?> mockParentSerializer = mock(Serializer.class);
+		Serializer<?> mockChildSerializer = mock(Serializer.class);
+
+		// Using LinkedHashMap to ensure the order is always wrong
+		Map<Class<?>, Serializer<?>> delegates = new LinkedHashMap<>();
+		delegates.put(Parent.class, mockParentSerializer);
+		delegates.put(Child.class, mockChildSerializer);
+
+		DelegatingByTypeSerializer serializer = new DelegatingByTypeSerializer(delegates, true);
+
+
+		Serializer<?> childSerializer = serializer.findDelegate(mock(Child.class));
+		Serializer<?> parentSerializer = serializer.findDelegate(mock(Parent.class));
+
+
+		assertThat(childSerializer).isEqualTo(mockChildSerializer);
+		assertThat(parentSerializer).isEqualTo(mockParentSerializer);
+	}
+
 	private void doTest(DelegatingSerializer serializer, DelegatingDeserializer deserializer) {
 		Headers headers = new RecordHeaders();
 		headers.add(new RecordHeader(DelegatingSerializer.VALUE_SERIALIZATION_SELECTOR, "bytes".getBytes()));

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the implementation: adds recordObservationsInBatch property, implements per-record observation logic in batch listeners, includes comprehensive tests, and documents the feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the description perfectly - the feature is implemented with proper property configuration, observation creation logic, integration tests, and documentation updates.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes implementing per-record observations in batch listeners with proper configuration, implementation, tests, and documentation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
