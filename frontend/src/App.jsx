import { useState } from 'react';
import {
  Button,
  Container,
  Textarea,
  VStack,
  Heading,
  useToast,
  Box,
  Badge,
  Spinner,
  Alert,
  AlertIcon,
  AlertTitle,
  Text,
  Divider,
  Flex,
  SimpleGrid,
  Stack,
  useBreakpointValue,
  Avatar
} from '@chakra-ui/react';

function App() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const toast = useToast();

  async function handleAnalyze() {
    if (!text.trim()) {
      toast({
        title: 'Error',
        description: 'Please enter some content to analyze.',
        status: 'error',
        duration: 3000,
        position: 'top',
      });
      return;
    }

    setLoading(true);
    try {
      const resp = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ content: text, source: 'user' })
      });
      if (!resp.ok) throw new Error('Analysis failed');
      const data = await resp.json();
      setResult(data);
    } catch (err) {
      toast({
        title: 'Analysis Failed',
        description: err.message,
        status: 'error',
        duration: 5000,
        position: 'top',
      });
    } finally {
      setLoading(false);
    }
  }

  // Responsive vertical/horizontal padding
  const padY = useBreakpointValue({ base: 6, md: 12 });
  const padX = useBreakpointValue({ base: 0, md: 0 });

  return (
    <Box
      minH="100vh"
      bgGradient="linear(to-br, teal.100, blue.100, pink.50)"
      w="100vw"
      overflowX="hidden"
    >
      <Container maxW="container.xl" p={0} minH="100vh">
        <SimpleGrid columns={{ base: 1, md: 2 }} spacing={8} minH="100vh">
          
          {/* Left Section: Info & About */}
          <Flex
            align="center"
            justify="center"
            py={padY}
            px={padX}
            bg="whiteAlpha.900"
            direction="column"
            minH="100vh"
            borderRadius={{ base: 0, md: '2xl' }}
            boxShadow={{ base: 'none', md: '2xl' }}
          >
            <VStack spacing={8} align="start" maxW="lg" width="100%">
              <Flex align="center" gap={4}>
                <Avatar src="/icon.png" size="lg" bg="teal.400" />
                <Heading
                  bgGradient="linear(to-r, teal.500, blue.500, pink.400)"
                  bgClip="text"
                  size="2xl"
                  fontWeight="bold"
                  letterSpacing={1}
                >
                  AI Anti-Disinformation Guardian
                </Heading>
              </Flex>
              <Text fontSize="xl" color="gray.600" fontWeight="medium">
                Welcome to the future of truth detection. This website lets anyone paste or type social media posts, news, or other content and instantly reveals the risk of misinformation using advanced agentic AI. 
              </Text>
              <Divider borderColor="teal.300" />

              <Stack spacing={6} mt={2}>
                <Box>
                  <Heading size="md" mb={2}>How does it work?</Heading>
                  <Text color="gray.500">
                    This app uses multiple AI agents in an orchestrated <b>Agent-to-Agent Protocol (A2A)</b> that collaboratively analyze, fact-check, and score each submission.   
                    <br />
                    It combines content awareness, fact-checking, and consensus-building for maximum reliability.
                  </Text>
                </Box>
                <Box>
                  <Heading size="md" mb={2}>Technologies Used</Heading>
                  <Text color="gray.500">
                    <b>Agentic AI</b> – Modular intelligence “agents” perform specialized tasks (like fact-checking and content analysis) and communicate through A2A protocol.<br />
                    <b>MCP (Main Control Point)</b> – Oversees agent tasks and verdicts.<br />
                    <b>FastAPI</b> – Python backend connects all logic and exposes agent endpoints.<br />
                    <b>Chakra UI</b> & <b>React</b> – Make this dashboard beautiful, robust, and responsive.
                  </Text>
                </Box>
                <Box>
                  <Heading size="md" mb={2}>Why Agentic AI?</Heading>
                  <Text color="gray.500">
                    Old approaches can be fooled by new tricks. Agentic AI is resilient: it adapts, cross-verifies, and delegates tasks to specialized sub-models that work like a team—making it state-of-the-art for disinformation detection.
                  </Text>
                </Box>
                <Box>
                  <Heading size="md" mb={2}>What is A2A Protocol?</Heading>
                  <Text color="gray.500">
                    A2A lets agents pass tasks, findings, and feedback among themselves—ensuring robust analysis via teamwork rather than single-model predictions. This is ideal for combating increasingly sophisticated misinformation.
                  </Text>
                </Box>
              </Stack>
            </VStack>
          </Flex>

          {/* Right Section: Analyzer */}
          <Flex
            align="center"
            justify="center"
            py={padY}
            px={padX}
            bg="transparent"
            direction="column"
            minH="100vh"
          >
            <VStack spacing={8} width="100%" maxW="lg" mx="auto" align="stretch">
              <Heading size="lg" textAlign="center" color="teal.800">
                Try Misinformation Analysis
              </Heading>
              <Textarea
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Paste content here (social post, news, etc)..."
                size="lg"
                borderColor="teal.400"
                focusBorderColor="blue.500"
                bg="white"
                rows={6}
                fontSize="md"
                minW="250px"
                boxShadow="md"
              />
              <Flex align="center" justify="center">
                <Button
                  px={10}
                  colorScheme="blue"
                  onClick={handleAnalyze}
                  isLoading={loading}
                  loadingText="Analyzing"
                  size="lg"
                  boxShadow="md"
                >
                  Analyze Content
                </Button>
              </Flex>

              {result && (
                <Box borderWidth={2} borderColor="blue.200" borderRadius="xl" p={6} shadow="md" bg="gray.50">
                  <Heading size="md" mb={4} color="blue.700">
                    Analysis Results
                  </Heading>
                  <Flex direction="row" gap={4} align="center" mb={4}>
                    <Badge
                      colorScheme={result.risk_score > 3 ? 'red' :
                                   result.risk_score > 1 ? 'yellow' : 'green'}
                      fontSize="lg"
                      py={2}
                      px={4}
                      borderRadius="xl"
                      letterSpacing={1}
                      boxShadow="sm"
                    >
                      Risk Score: {result.risk_score}/5
                    </Badge>
                    {loading && <Spinner color="teal.400" />}
                  </Flex>
                  <VStack mt={4} spacing={3} align="stretch">
                    {result.fact_check_results?.length ? (
                      result.fact_check_results.map((fact, i) => (
                        <Alert
                          key={i}
                          status={fact.verification === 'VERIFIED' ? 'success' :
                                  fact.verification === 'DEBUNKED' ? 'error' : 'warning'}
                          variant="subtle"
                          borderRadius="lg"
                          bg={
                            fact.verification === 'VERIFIED'
                              ? 'green.50'
                              : fact.verification === 'DEBUNKED'
                              ? 'red.50'
                              : 'yellow.50'
                          }
                        >
                          <AlertIcon />
                          <AlertTitle>{fact.verification}:</AlertTitle>
                          <Text ml={2}>{fact.claim}</Text>
                        </Alert>
                      ))
                    ) : (
                      <Text color="gray.500">No fact-check results available.</Text>
                    )}
                  </VStack>
                </Box>
              )}
            </VStack>
          </Flex>
        </SimpleGrid>
      </Container>
    </Box>
  );
}

export default App;
